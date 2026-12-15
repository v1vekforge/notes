import re
from datetime import datetime, timedelta
from unittest.mock import patch
from urllib.parse import urlsplit

from django.core import mail
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .account_security import verification_tokens
from .models import Account


@override_settings(FIELDNOTE_PUBLIC_ORIGIN="https://fieldnote.example", ALLOWED_HOSTS=["testserver", "host.example"])
class EmailAccountTests(TestCase):
    old = "maple-canoe-ripple-713"
    new = "starling-river-pencil-482"

    def make_account(self, email="reader@example.com", verified=True):
        return Account.objects.create_user(email, email, self.old,
                                           email_verified_at=timezone.now() if verified else None)

    def link(self):
        return urlsplit(re.search(r"https?://[^\s]+", mail.outbox[-1].body).group())

    def test_registration_verification_gate_and_one_use_link(self):
        response = self.client.post(reverse("register"), {"email":"reader@example.com", "password1":self.old, "password2":self.old},
                                    HTTP_HOST="host.example")
        self.assertRedirects(response, reverse("verification_pending"))
        self.assertRedirects(self.client.get(reverse("home")), reverse("verification_pending"))
        self.assertEqual(mail.outbox[0].to, ["reader@example.com"])
        link = self.link()
        self.assertEqual(link.netloc, "fieldnote.example")
        opened = self.client.get(link.path)
        self.assertEqual(opened.status_code,302)
        self.assertEqual(opened["Referrer-Policy"], "no-referrer")
        confirm = opened.url
        self.assertTrue(confirm.endswith("/confirm/"))
        self.assertContains(self.client.get(confirm), "Confirm email")
        self.assertIsNone(Account.objects.get(email="reader@example.com").email_verified_at)
        self.assertContains(self.client.post(confirm), "Email verified")
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        self.assertEqual(self.client.get(link.path).status_code,400)
        self.assertEqual(self.client.post(confirm).status_code,400)

    def test_existing_accounts_are_gated_without_losing_workspaces(self):
        user = self.make_account(verified=False)
        workspace = user.workspaces.create(name="Already here")
        self.client.force_login(user)
        self.assertRedirects(self.client.get(reverse("workspace", args=[workspace.pk])), reverse("verification_pending"))
        self.client.post(reverse("verification_resend"))
        link = self.client.get(self.link().path).url
        self.assertEqual(self.client.post(link).status_code,200)
        self.assertContains(self.client.get(reverse("workspace", args=[workspace.pk])), "Already here")

    def test_verify_has_distinct_ttl_and_cannot_accept_an_expired_link(self):
        account = self.make_account(verified=False)
        with patch.object(verification_tokens,"_now",return_value=datetime.now()-timedelta(hours=2)):
            still_valid = verification_tokens.make_token(account)
        with patch.object(verification_tokens,"_now",return_value=datetime.now()-timedelta(hours=25)):
            expired = verification_tokens.make_token(account)
        self.assertTrue(verification_tokens.check_token(account,still_valid))
        self.assertFalse(verification_tokens.check_token(account,expired))

    def test_password_reset_rotates_password_and_invalidates_existing_session_and_link(self):
        account = self.make_account()
        active = Client()
        active.login(username=account.username,password=self.old)
        requested = self.client.post(reverse("password_reset"), {"email":account.email},HTTP_HOST="host.example")
        self.assertRedirects(requested, reverse("password_reset_done"))
        invitation = self.link()
        self.assertEqual(invitation.netloc,"fieldnote.example")
        response = self.client.get(invitation.path)
        self.assertEqual(response.status_code,302)
        self.assertTrue(response.url.endswith("/set-password/"))
        self.assertRedirects(self.client.post(response.url,{"new_password1":self.new,"new_password2":self.new}),
                             reverse("password_reset_complete"))
        self.assertFalse(Client().login(username=account.username,password=self.old))
        self.assertTrue(Client().login(username=account.username,password=self.new))
        self.assertEqual(active.get(reverse("home")).status_code,302)
        self.assertContains(self.client.get(invitation.path), "Reset link unavailable")

    def test_generic_response_and_rate_limit_per_address(self):
        account = self.make_account()
        not_verified = self.make_account("unchecked@example.com",verified=False)
        url=reverse("password_reset")
        for addr in ("missing@example.com", not_verified.email, *[account.email]*5):
            self.assertRedirects(self.client.post(url,{"email":addr}), reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox),3)
        self.assertTrue(all(m.to == [account.email] for m in mail.outbox))

    def test_verification_resend_requires_post_and_csrf(self):
        user=self.make_account(verified=False)
        client=Client(enforce_csrf_checks=True)
        client.force_login(user)
        self.assertEqual(client.get(reverse("verification_resend")).status_code,405)
        self.assertEqual(client.post(reverse("verification_resend")).status_code,403)
        self.assertEqual(len(mail.outbox),0)

    def test_password_change_requires_current_password_and_keeps_only_current_session(self):
        account = self.make_account()
        c, other = Client(), Client()
        c.login(username=account.username,password=self.old)
        other.login(username=account.username,password=self.old)
        url = reverse("password_change")
        wrong = c.post(url, {"old_password":"incorrect","new_password1":self.new,"new_password2":self.new})
        self.assertContains(wrong, "incorrect")
        changed = c.post(url, {"old_password":self.old,"new_password1":self.new,"new_password2":self.new})
        self.assertRedirects(changed,reverse("password_change_done"))
        self.assertEqual(c.get(reverse("home")).status_code,200)
        self.assertEqual(other.get(reverse("home")).status_code,302)

    def test_prune_removes_expired_counters_not_active_ones(self):
        from django.core.management import call_command
        from .models import MailQuota

        now = timezone.now()
        MailQuota.objects.create(key="old", window_started_at=now-timedelta(hours=3),count=3)
        MailQuota.objects.create(key="new", window_started_at=now,count=3)
        call_command("prune_mail_quotas")
        self.assertEqual(list(MailQuota.objects.values_list("key",flat=True)),["new"])

    def test_verify_form_keeps_same_origin_and_rejects_null_origin(self):
        self.make_account(verified=False)
        client = Client(enforce_csrf_checks=True)
        client.login(username="reader@example.com", password=self.old)
        client.get(reverse("verification_pending"))
        csrf = client.cookies["csrftoken"].value
        client.post(reverse("verification_resend"), {"csrfmiddlewaretoken": csrf})
        redir = client.get(self.link().path)
        self.assertEqual(redir["Referrer-Policy"], "no-referrer")
        form = client.get(redir.url)
        self.assertEqual(form["Referrer-Policy"], "same-origin")
        csrf = client.cookies["csrftoken"].value
        self.assertEqual(client.post(redir.url, {"csrfmiddlewaretoken": csrf}, HTTP_ORIGIN="null").status_code, 403)
        self.assertContains(client.post(redir.url, {"csrfmiddlewaretoken": csrf}, HTTP_ORIGIN="http://testserver"), "Email verified")

    def test_reset_form_keeps_same_origin_and_rejects_cross_site_origin(self):
        self.make_account()
        client = Client(enforce_csrf_checks=True)
        client.get(reverse("password_reset"))
        csrf = client.cookies["csrftoken"].value
        client.post(reverse("password_reset"), {"email":"reader@example.com", "csrfmiddlewaretoken":csrf})
        redir = client.get(self.link().path)
        self.assertEqual(redir["Referrer-Policy"], "no-referrer")
        self.assertEqual(client.get(redir.url)["Referrer-Policy"], "same-origin")
        payload = {"new_password1":self.new, "new_password2":self.new, "csrfmiddlewaretoken":client.cookies["csrftoken"].value}
        self.assertEqual(client.post(redir.url,payload,HTTP_ORIGIN="https://untrusted.example").status_code,403)
        self.assertRedirects(client.post(redir.url,payload,HTTP_ORIGIN="http://testserver"), reverse("password_reset_complete"))
