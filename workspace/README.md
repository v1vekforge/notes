# Fieldnote

Fieldnote is the original-branded workspace application being developed alongside the original Notes app. Phase 1 is under development, not a production deployment or a claim of feature parity.

## Run locally

Use Python 3.12 and open a terminal in this directory. The app uses SQLite only in explicit development mode.

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
FIELDNOTE_DEBUG=1 python manage.py migrate
FIELDNOTE_DEBUG=1 python manage.py runserver 127.0.0.1:8000
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1` and set `$env:FIELDNOTE_DEBUG = "1"` before running the management commands. Open http://127.0.0.1:8000 and register using a test email address. In development, open verification and reset links printed in the terminal; no external email is sent. Always use the configured origin; the default is `http://127.0.0.1:8000`. The original standalone app still runs from the repository's root `index.html`; existing browser-stored notes are neither moved nor read.

## Verification

```sh
FIELDNOTE_DEBUG=1 python manage.py test
FIELDNOTE_DEBUG=1 python manage.py makemigrations --check --dry-run
```

See [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md) and [feature tracker](docs/FEATURES.md). The tracker lists every requirement in source order, including duplicate labels that differ in context.
