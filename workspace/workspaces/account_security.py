from datetime import timedelta

from django.conf import settings
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.db import transaction
from django.shortcuts import redirect
from django.urls import resolve, Resolver404
from django.utils import timezone
from django.utils.crypto import salted_hmac

from .models import MailQuota


class VerificationGate:
    """A session proves a password, not possession of an email address."""
    allowed = frozenset({
        "login", "logout", "verification_pending", "verification_resend", "verification_confirm",
        "password_reset", "password_reset_done", "password_reset_confirm", "password_reset_complete",
    })

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user = request.user
        if user.is_authenticated and user.email_verified_at is None:
            try:
                route = resolve(request.path_info).url_name
            except Resolver404:
                return self.get_response(request)
            if route not in self.allowed:
                return redirect("verification_pending")
        return self.get_response(request)


class VerificationToken(PasswordResetTokenGenerator):
    key_salt = "fieldnote.email-ownership.v1"

    def _make_hash_value(self, user, timestamp):
        return f"{user.pk}:{user.password}:{timestamp}:{user.email}:{user.email_verified_at}"

    def check_token(self, user, token):
        from django.utils.crypto import constant_time_compare
        from django.utils.http import base36_to_int

        if not user or not token or user.email_verified_at is not None:
            return False
        try:
            timestamp = base36_to_int(token.split("-", 1)[0])
        except (AttributeError, TypeError, ValueError):
            return False
        age = self._num_seconds(self._now()) - timestamp
        if not 0 <= age <= settings.FIELDNOTE_VERIFICATION_TIMEOUT:
            return False
        return any(constant_time_compare(self._make_token_with_timestamp(user, timestamp, secret), token)
                   for secret in [self.secret, *self.secret_fallbacks])


verification_tokens = VerificationToken()


def mail_allowed(request, address, purpose):
    # Never trust X-Forwarded-For directly. Configure the ingress to enforce its own client limits.
    ip = request.META.get("REMOTE_ADDR", "unknown")
    limits = ((f"{purpose}:ip:{ip}", 20), (f"{purpose}:address:{address.casefold()}", 3))
    now = timezone.now()
    with transaction.atomic():
        rows = []
        for value, maximum in limits:
            key = salted_hmac("fieldnote.mail-quota.v1", value, algorithm="sha256").hexdigest()
            bucket, _ = MailQuota.objects.select_for_update().get_or_create(
                key=key, defaults={"window_started_at": now}
            )
            if bucket.window_started_at <= now - timedelta(hours=1):
                bucket.count, bucket.window_started_at = 0, now
            if bucket.count >= maximum:
                return False
            rows.append(bucket)
        for bucket in rows:
            bucket.count += 1
            bucket.save(update_fields=("count", "window_started_at"))
    return True
