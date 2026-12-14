from django.test import Client, TestCase
from django.utils import timezone
from django.urls import reverse

from .models import Account, Page, Workspace


class WorkspaceFlowTests(TestCase):
    password = "mulberry-grove-Sierra-918"

    def setUp(self):
        self.owner = Account.objects.create_user("owner@example.com", "owner@example.com", self.password)
        self.other = Account.objects.create_user("other@example.com", "other@example.com", self.password)
        self.space = Workspace.objects.create(owner=self.owner, name="Study")
        self.other_space = Workspace.objects.create(owner=self.other, name="Private space")
        Account.objects.filter(pk__in=[self.owner.pk, self.other.pk]).update(email_verified_at=timezone.now())
        self.client.force_login(self.owner)

    def test_registration_creates_personal_space_and_hashes_password(self):
        c = Client()
        result = c.post(reverse("register"), {"email":"NEW@example.com", "password1":self.password, "password2":self.password})
        self.assertRedirects(result, reverse("verification_pending"))
        new = Account.objects.get(email="new@example.com")
        self.assertEqual(new.username, "new@example.com")
        self.assertNotEqual(new.password, self.password)
        self.assertTrue(new.check_password(self.password))
        self.assertTrue(new.workspaces.filter(name="Personal workspace").exists())
        c.logout()
        self.assertContains(c.post(reverse("register"), {"email":"new@example.com", "password1":self.password, "password2":self.password}), "already registered")

    def test_login_and_post_only_logout(self):
        c = Client()
        self.assertRedirects(c.post(reverse("login"), {"username":"OWNER@EXAMPLE.COM","password":self.password}), reverse("home"))
        self.assertEqual(c.get(reverse("logout")).status_code, 405)
        self.assertRedirects(c.post(reverse("logout")), reverse("login"))
        self.assertEqual(c.get(reverse("home")).status_code, 302)

    def test_create_switch_rename_workspace(self):
        self.client.post(reverse("workspace_add"), {"name":"Work","description":"Drafts"})
        new = self.owner.workspaces.get(name="Work")
        self.assertContains(self.client.get(reverse("home")), "Study")
        self.assertContains(self.client.get(reverse("home")), "Work")
        self.assertRedirects(self.client.post(reverse("workspace_edit", args=[new.pk]), {"name":"Studio","description":"Saved"}), reverse("workspace", args=[new.pk]))
        self.assertContains(self.client.get(reverse("workspace", args=[new.pk])), "Studio")
        self.assertContains(self.client.get(reverse("workspace", args=[new.pk])), "Saved")
        self.assertContains(self.client.get(reverse("workspace", args=[self.space.pk])), "Study")

    def test_nested_page_edit_search_trash_restore(self):
        s = self.space
        self.client.post(reverse("page_add", args=[s.pk]), {"title":"Networking","body":""})
        parent = s.pages.get(title="Networking")
        self.client.post(reverse("page_add", args=[s.pk]) + f"?parent={parent.pk}", {"title":"Protocols","body":"TCP"})
        child = s.pages.get(title="Protocols")
        self.assertEqual(child.parent, parent)
        url = reverse("page", args=[s.pk, child.pk])
        self.client.post(url, {"title":"DNS notes","body":"UDP resolver"})
        result = self.client.get(reverse("workspace", args=[s.pk]), {"q":"resolver"})
        self.assertContains(result, "DNS notes")
        self.assertContains(self.client.get(url), "Networking")
        trash = reverse("page_trash", args=[s.pk, child.pk])
        self.assertEqual(self.client.get(trash).status_code,405)
        self.client.post(trash)
        self.assertEqual(self.client.get(url).status_code,404)
        self.assertNotContains(self.client.get(reverse("workspace", args=[s.pk]), {"q":"resolver"}),"DNS notes")
        self.assertContains(self.client.get(reverse("trash", args=[s.pk])),"DNS notes")
        self.assertRedirects(self.client.post(reverse("page_restore", args=[s.pk, child.pk])),url)

    def test_cross_workspace_requests_fail_closed(self):
        other = Page.objects.create(workspace=self.other_space, title="Do not expose", body="Secret")
        for route in ("workspace","workspace_edit","trash"):
            self.assertEqual(self.client.get(reverse(route,args=[self.other_space.pk])).status_code,404)
        for route in ("page","page_trash","page_restore"):
            self.assertEqual(self.client.post(reverse(route,args=[self.other_space.pk,other.pk])).status_code,404)
        self.assertEqual(self.client.get(reverse("page", args=[self.space.pk,other.pk])).status_code,404)
        self.assertEqual(self.client.post(reverse("page_add",args=[self.space.pk])+f"?parent={other.pk}",{"title":"Invalid"}).status_code,404)
        self.assertNotContains(self.client.get(reverse("workspace", args=[self.space.pk]),{"q":"Secret"}),"Do not expose")

    def test_csrf_and_html_escaping(self):
        c=Client(enforce_csrf_checks=True)
        c.force_login(self.owner)
        url = reverse("workspace_add")
        self.assertEqual(c.post(url, {"name":"No token"}).status_code,403)
        p=Page.objects.create(workspace=self.space,title="<script>alert(1)</script>")
        result=self.client.get(reverse("page",args=[self.space.pk,p.pk]))
        self.assertNotContains(result,"<script>alert(1)</script>")
        self.assertContains(result,"&lt;script&gt;")

    def test_move_favourites_and_recent_are_scoped(self):
        s = self.space
        p = Page.objects.create(workspace=s, title="Origin")
        c = Page.objects.create(workspace=s, title="Child", parent=p)
        target = Page.objects.create(workspace=s, title="Target")
        other = Page.objects.create(workspace=self.other_space, title="Other")
        move = reverse("page_move",args=[s.pk,p.pk])
        self.assertContains(self.client.post(move,{"parent":c.pk}),"cannot be moved")
        self.assertContains(self.client.post(move,{"parent":other.pk}),"valid choice")
        self.assertEqual(self.client.post(move,{"parent":target.pk}).status_code,302)
        p.refresh_from_db()
        self.assertEqual(p.parent,target)
        self.client.post(reverse("page_visit",args=[s.pk,p.pk]))
        self.client.post(reverse("page_favourite",args=[s.pk,p.pk]),{"favourite":"1"})
        result=self.client.get(reverse("workspace",args=[s.pk]))
        self.assertContains(result,"Recently opened")
        self.assertContains(result,"Favourites")
        self.assertNotContains(result,"Other")
