from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from workspaces.models import MailQuota


class Command(BaseCommand):
    help = "Remove account-email request counters outside their one-hour window."

    def handle(self, *args, **options):
        cutoff = timezone.now() - timedelta(hours=2)
        count, _ = MailQuota.objects.filter(window_started_at__lt=cutoff).delete()
        self.stdout.write(f"Pruned {count} expired counter(s).")
