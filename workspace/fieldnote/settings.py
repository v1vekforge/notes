import os
from pathlib import Path
from urllib.parse import urlsplit

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
DEBUG = os.getenv("FIELDNOTE_DEBUG") == "1"
SECRET_KEY = os.getenv("FIELDNOTE_SECRET_KEY")
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured("FIELDNOTE_SECRET_KEY is required.")
    SECRET_KEY = "django-insecure-development-only-never-use-in-production"
if not DEBUG and len(SECRET_KEY) < 50:
    raise ImproperlyConfigured("FIELDNOTE_SECRET_KEY must be at least 50 characters.")
ALLOWED_HOSTS = [x.strip() for x in os.getenv("FIELDNOTE_HOSTS", "localhost,127.0.0.1").split(",") if x.strip()]
ROOT_URLCONF = "fieldnote.urls"
INSTALLED_APPS = [
    "django.contrib.auth", "django.contrib.contenttypes", "django.contrib.sessions",
    "django.contrib.messages", "django.contrib.staticfiles", "workspaces",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "workspaces.account_security.VerificationGate",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates", "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request", "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
if os.getenv("PGDATABASE"):
    DATABASES = {"default": {
        "ENGINE": "django.db.backends.postgresql",
        **{k: os.environ.get(v, "") for k, v in {
            "NAME":"PGDATABASE", "USER":"PGUSER", "PASSWORD":"PGPASSWORD",
            "HOST":"PGHOST", "PORT":"PGPORT",
        }.items()},
        "OPTIONS": {"sslmode": os.getenv("PGSSLMODE", "verify-full")},
    }}
elif DEBUG:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
else:
    raise ImproperlyConfigured("Production requires PostgreSQL.")
AUTH_PASSWORD_VALIDATORS = [{"NAME": f"django.contrib.auth.password_validation.{v}"} for v in (
    "UserAttributeSimilarityValidator", "MinimumLengthValidator", "CommonPasswordValidator", "NumericPasswordValidator",
)]
AUTH_PASSWORD_VALIDATORS[1]["OPTIONS"] = {"min_length": 12}
AUTH_USER_MODEL = "workspaces.Account"
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "home"
LOGOUT_REDIRECT_URL = "login"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
USE_TZ = True
X_FRAME_OPTIONS = "DENY"
SECURE_SSL_REDIRECT = not DEBUG
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_SAMESITE = "Lax"
SECURE_HSTS_SECONDS = 31536000 if not DEBUG else 0
SECURE_REFERRER_POLICY = "same-origin"
DATA_UPLOAD_MAX_MEMORY_SIZE = 524288

# Account email links are built from configuration, never the HTTP Host header.

FIELDNOTE_PUBLIC_ORIGIN = os.getenv("FIELDNOTE_PUBLIC_ORIGIN", "http://127.0.0.1:8000" if DEBUG else "").rstrip("/")
_origin = urlsplit(FIELDNOTE_PUBLIC_ORIGIN)
if (
    _origin.scheme not in ({"http", "https"} if DEBUG else {"https"})
    or not _origin.hostname or _origin.hostname not in ALLOWED_HOSTS
    or _origin.username or _origin.password or _origin.path or _origin.query or _origin.fragment
):
    raise ImproperlyConfigured("FIELDNOTE_PUBLIC_ORIGIN must be a configured, trusted origin.")
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = os.getenv("FIELDNOTE_FROM_EMAIL", "Fieldnote <no-reply@example.test>")
EMAIL_TIMEOUT = 8
if not DEBUG:
    EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
    EMAIL_HOST = os.getenv("FIELDNOTE_SMTP_HOST")
    EMAIL_PORT = int(os.getenv("FIELDNOTE_SMTP_PORT", "587"))
    EMAIL_HOST_USER = os.getenv("FIELDNOTE_SMTP_USER", "")
    EMAIL_HOST_PASSWORD = os.getenv("FIELDNOTE_SMTP_PASSWORD", "")
    EMAIL_USE_TLS = True
    if not EMAIL_HOST or not os.getenv("FIELDNOTE_FROM_EMAIL"):
        raise ImproperlyConfigured("Production requires a configured TLS SMTP server and sender.")
PASSWORD_RESET_TIMEOUT = 60 * 60
FIELDNOTE_VERIFICATION_TIMEOUT = 24 * 60 * 60
