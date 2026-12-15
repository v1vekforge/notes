import logging
from smtplib import SMTPException
from urllib.parse import urlsplit

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.db import transaction
from django.shortcuts import redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods, require_POST, require_safe

from .account_security import mail_allowed, verification_tokens
from .models import Account

log = logging.getLogger(__name__)
_VERIFY_SESSION = "_fieldnote_verify"


def send_verification(request, user):
    if not mail_allowed(request, user.email, "verify"):
        return
    url = settings.FIELDNOTE_PUBLIC_ORIGIN + reverse("verification_confirm", kwargs={
        "uid": urlsafe_base64_encode(force_bytes(user.pk)), "token": verification_tokens.make_token(user),
    })
    try:
        send_mail("Verify your Fieldnote email",
                  "Confirm ownership of this email address in Fieldnote:\n\n"
                  f"{url}\n\nIf you did not create this account, ignore this message.",
                  settings.DEFAULT_FROM_EMAIL, [user.email])
    except (SMTPException, OSError):
        # Don't log provider errors containing addresses or message body.
        log.warning("Fieldnote verification email delivery failed")


@login_required
@require_safe
@never_cache
def verification_pending(request):
    if request.user.email_verified_at:
        return redirect("home")
    return render(request, "workspaces/verification.html", {"state": "pending"})


@login_required
@require_POST
def verification_resend(request):
    if request.user.email_verified_at is None:
        send_verification(request, request.user)
        messages.info(request, "If delivery is available, a verification link will arrive shortly.")
    return redirect("verification_pending")


def _account_from_uid(uid, lock=False):
    if len(uid) > 32:
        return None
    try:
        key = Account._meta.pk.to_python(urlsafe_base64_decode(uid).decode("ascii"))
        users = Account.objects.select_for_update() if lock else Account.objects
        return users.filter(pk=key, is_active=True).first()
    except (OverflowError, ValueError, UnicodeError, ValidationError):
        return None


@require_http_methods(["GET", "HEAD", "POST"])
@never_cache
def verification_confirm(request, uid, token):
    def page(state, status=200):
        response = render(request, "workspaces/verification.html", {"state": state}, status=status)
        # The clean form has no token in its URL. On Chrome, no-referrer on a
        # form document sends Origin: null on POST, which Django correctly rejects.
        response["Referrer-Policy"] = "same-origin"
        return response

    if token != "confirm":
        if request.method == "POST":
            return page("invalid", 400)
        user = _account_from_uid(uid)
        if not user or not verification_tokens.check_token(user, token):
            return page("invalid", 400)
        if request.method == "HEAD":
            return page("confirm")
        request.session[_VERIFY_SESSION] = [uid, token]
        response = redirect("verification_confirm", uid=uid, token="confirm")
        response["Referrer-Policy"] = "no-referrer"
        return response

    stored = request.session.get(_VERIFY_SESSION)
    if not stored or stored[0] != uid:
        return page("invalid", 400)
    if request.method != "POST":
        return page("confirm")
    with transaction.atomic():
        user = _account_from_uid(uid, lock=True)
        if not user or not verification_tokens.check_token(user, stored[1]):
            return page("invalid", 400)
        user.email_verified_at = timezone.now()
        user.save(update_fields=("email_verified_at",))
    request.session.pop(_VERIFY_SESSION, None)
    return page("verified")


class RecoveryForm(PasswordResetForm):
    def get_users(self, email):
        return (user for user in super().get_users(email) if user.email_verified_at is not None)

    def send_mail(self, subject_template_name, email_template_name, context,
                  from_email, to_email, html_email_template_name=None):
        # Avoid Django's fallback logger emitting email or provider exception content.
        from django.template.loader import render_to_string

        subject = "".join(render_to_string(subject_template_name, context).splitlines())
        body = render_to_string(email_template_name, context)
        try:
            send_mail(subject, body, from_email, [to_email])
        except (SMTPException, OSError):
            log.warning("Fieldnote recovery email delivery failed")


class RecoveryRequest(PasswordResetView):
    form_class = RecoveryForm
    template_name = "workspaces/recovery_request.html"
    email_template_name = "workspaces/recovery_email.txt"
    subject_template_name = "workspaces/recovery_subject.txt"
    success_url = reverse_lazy("password_reset_done")

    def form_valid(self, form):
        if mail_allowed(self.request, form.cleaned_data["email"], "recover"):
            origin = urlsplit(settings.FIELDNOTE_PUBLIC_ORIGIN)
            form.save(domain_override=origin.netloc, use_https=origin.scheme == "https",
                      email_template_name=self.email_template_name, subject_template_name=self.subject_template_name,
                      from_email=settings.DEFAULT_FROM_EMAIL, request=self.request)
        return redirect(self.success_url)


class RecoveryConfirm(PasswordResetConfirmView):
    template_name = "workspaces/recovery_confirm.html"
    post_reset_login = False
    success_url = reverse_lazy("password_reset_complete")

    def dispatch(self, request, *args, **kwargs):
        if request.method == "POST":
            with transaction.atomic():
                _account_from_uid(kwargs["uidb64"], lock=True)
                response = super().dispatch(request, *args, **kwargs)
        else:
            response = super().dispatch(request, *args, **kwargs)
        # Keep bearer-token redirects private, but allow same-origin form POSTs
        # from the token-free confirmation page so CSRF checks still work.
        is_clean_form = kwargs.get("token") == self.reset_url_token
        response["Referrer-Policy"] = "same-origin" if is_clean_form else "no-referrer"
        return response
