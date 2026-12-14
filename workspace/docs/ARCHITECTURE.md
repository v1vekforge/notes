# Architecture and decisions

## Baseline and strategy

The original Notes app is a self-contained HTML/CSS/JavaScript application. It persists plain-text notes in browser localStorage under `v1vekforge-notes-v1`; it has no server, network upload, user identity, shared schema or test runner. Keep root files and that key unchanged. Fieldnote is isolated under `workspace/`. A later explicit import can show a preview, map notes to the chosen destination, and deduplicate without mutating legacy storage.

Use a modular monolith first: Python 3.12 and Django 5.2 LTS for ORM/migrations, templates, forms, authentication and session middleware. The current lock is in requirements.txt; it includes Psycopg for PostgreSQL and transitive dependencies. Use PostgreSQL for real environments, named and reversible migrations, and SQLite only for local dev/fast tests. Use server-rendered HTML as the keyboard-friendly baseline. Introduce TypeScript with ProseMirror for the block editor, and Yjs only when durable collaboration is ready. Keep editor document schema versioned, independent of ProseMirror UI components. No original branding assets are copied from other products.

## Boundaries

| Module | Data and responsibilities | Consistency boundary |
|---|---|---|
| Identity and tenancy | Accounts, devices, sessions, workspace membership and policy | Verify workspace and resource on every read/write; out-of-tenant IDs return not found |
| Authoring | Pages, typed hierarchical blocks, media references, templates and versions | Postgres transactions; versioned snapshots; controlled migration from plain text into paragraph blocks |
| Structured data | Data sources, schema, records, views, filters, formulas and charts | Typed operators; indexed queries, deterministic calculations, relation cycle/budget limits |
| Collaboration | Threads, mentions, presence, edits and history | Re-authorize each socket subscription and apply; CRDT updates snapshotted to durable storage |
| Jobs and integration | Outbox, reminders, imports, publishing, provider events and scheduled work | Worker isolation, idempotency keys, retries/dead-letter queue, per-tenant credentials |
| Search and AI | PostgreSQL FTS, then pgvector when evaluated; retrieval, provider adapter and tool broker | ACL checks before candidate retrieval and again before rendering, citations or tool actions |
| Commerce and governance | Entitlements, invoices, audit, usage and retention | Verified webhooks, immutable event trail, audit-controlled admin, reconciliation |

Asset storage target: S3-compatible private buckets with signed, expiring access after ACL verification, quarantine and scanning, type/size limits, and a separate public publishing path. For notifications, queues and WebSockets, evaluate Redis-backed workers/Django Channels against actual throughput and operational needs. Use a versioned REST/OpenAPI surface and a separate public publishing host/cookie boundary. UI target: semantic DOM, responsive layouts and system tokens; Windows/macOS desktop shell, Android/iOS clients, native capture and extension APIs are distinct deliverables with real-device and accessibility gates. Choose provider, SDK, hosting, billing regions and credentials at their phase, not by hard-coding integrations now.

## Current security boundary

Implemented: owner-scoped workspace and page lookups, cross-tenant parent checks, database-backed sessions, password validation and framework hashing, CSRF, server escaping, POST-only destructive operations, parameterized ORM and transactions around tree writes. Production settings fail without a secret and PostgreSQL, use HTTPS redirect/secure cookies/HSTS and default to PostgreSQL certificate verification. Do not turn off TLS validation for production. HTTPS ingress must sanitize forwarding headers and have an explicit trust policy; do not blindly trust browser-supplied proxy headers.

**Do not deploy publicly yet.** Production gates still include live SMTP and PostgreSQL/browser testing, ingress and login rate limiting, abuse monitoring, broader identity lifecycle features, dependency scanning, backups and restore drills, log redaction, alerts, and staging review. No OAuth, Apple/Google, passkeys, MDM, object storage, collaboration, integrations, AI service or billing is activated here. HSTS subdomains/preload are intentionally not set until a deployment owns and validates the entire domain tree. No regulatory certification is claimed.

## Phase 1A limits and validation

Owner-only personal workspaces, plain-text saved documents, and no shared ACLs yet. The sidebar shows up to 100 top-level links; the workspace list and trash paginate. Nesting is capped at 32 levels for predictable traversal. Trash does not accept a parent with live subpages; descendants must be moved or trashed first. Recent opens are recorded only on explicit open buttons in page lists, not direct or browser links. Search is a scoped SQL substring query, not indexed full-text yet. On concurrent edits to a plain-text page, last write wins; no conflict-safe collaborative editing is implied.

The initial seven Django integration tests passed with SQLite, covering registration/login, workspace creation/navigation/editing, nested pages, title/body edits, search, soft delete/restore, moves, favourites/recent-list behavior, cross-tenant boundary, CSRF and escaping. Migration drift check passed. No live PostgreSQL server, browser/device matrix or production infrastructure was exercised.

## Phase 1B: account lifecycle

- Email ownership is required for workspace access. Existing accounts keep their workspaces; they sign in with their existing password and request verification before continuing. No accounts are automatically treated as verified. A verification link requires an explicit CSRF-protected confirmation after the token is moved out of the browser address. It expires after 24 hours and becomes unusable after activation or a password change.
- Recovery uses a 60-minute Django token for verified accounts only. Resetting the password invalidates the old password, token and prior sessions. Authenticated users can also change their password with their current credential; this keeps the current session alive and invalidates other sessions.
- Development uses the console email backend; production requires a non-secret canonical `FIELDNOTE_PUBLIC_ORIGIN` (HTTPS and included in `FIELDNOTE_HOSTS`), `FIELDNOTE_SMTP_HOST`, `FIELDNOTE_FROM_EMAIL`, plus `FIELDNOTE_SMTP_USER`, `FIELDNOTE_SMTP_PASSWORD` and optionally `FIELDNOTE_SMTP_PORT`. Supply secrets via the runtime secret store. Do not include token URLs in proxy/application access logs. Tested deliveries use Django's local test mailbox, not a live SMTP account.
- Verification and recovery requests have separate per-address and per-peer counters stored as keyed digests, with a one-hour window. Schedule `python manage.py prune_mail_quotas` in deployed operations to remove expired counters. Behind proxies, enforce client-IP throttles independently at the trusted edge; the application does not accept arbitrary forwarding headers. Recovery responses do not disclose address eligibility; production still needs an asynchronous mail queue to minimize deliverability timing signals and provide retries.
