import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


class Account(AbstractUser):
    # Store the normalized email as both username (Django auth identifier) and email.
    email = models.EmailField(unique=True)
    email_verified_at = models.DateTimeField(null=True, blank=True)


class Workspace(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(Account, on_delete=models.CASCADE, related_name="workspaces")
    name = models.CharField(max_length=120)
    description = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return self.name


class Page(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    workspace = models.ForeignKey(Workspace, on_delete=models.CASCADE, related_name="pages")
    parent = models.ForeignKey("self", on_delete=models.PROTECT, null=True, blank=True, related_name="children")
    title = models.CharField(max_length=160)
    body = models.TextField(blank=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-updated_at", "id")
        indexes = [models.Index(fields=("workspace", "deleted_at", "parent"))]

    def __str__(self):
        return self.title


class PageVisit(models.Model):
    account = models.ForeignKey(Account, on_delete=models.CASCADE)
    page = models.ForeignKey(Page, on_delete=models.CASCADE)
    last_seen = models.DateTimeField(null=True, blank=True)
    favourite = models.BooleanField(default=False)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("account", "page"), name="unique_account_page_visit")]
        indexes = [models.Index(fields=("account", "last_seen"))]


class MailQuota(models.Model):
    key = models.CharField(primary_key=True, max_length=64)
    window_started_at = models.DateTimeField(db_index=True)
    count = models.PositiveIntegerField(default=0)
