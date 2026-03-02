# Backlog

Priority scale:

- P0: required for safe/public baseline
- P1: high value next
- P2: important but can wait
- P3: nice-to-have

Status values:

- `todo`
- `in_progress`
- `done`

## Milestone A - OSS Client Baseline (Privacy-first)

Goal: ship a strong open source release with no required backend storage.

## A1. Output escaping and sanitization

- Priority: P0
- Status: `todo`
- Scope:
  - escape node fields before rendering chart content
  - remove unsafe `innerHTML` patterns where possible
- Acceptance criteria:
  - injecting `<script>` or HTML tags into node fields does not execute
  - unit/integration tests cover XSS payloads

## A2. Payload limits and validation hardening

- Priority: P0
- Status: `todo`
- Scope:
  - enforce max request size and per-field length limits
  - enforce max node count / member count bounds
- Acceptance criteria:
  - oversized payloads return explicit 4xx errors
  - tests cover size-limit behavior

## A3. Production-safe runtime defaults

- Priority: P0
- Status: `todo`
- Scope:
  - disable debug mode by default
  - add environment-driven config profile
- Acceptance criteria:
  - debug is off unless explicitly enabled
  - startup docs include environment config examples

## A4. Browser-only storage adapter

- Priority: P1
- Status: `todo`
- Scope:
  - persist chart in localStorage/browser state without backend dependency
- Acceptance criteria:
  - app runs from static host and can save/load locally

## A5. File import/export UX

- Priority: P1
- Status: `todo`
- Scope:
  - add explicit "Export JSON" and "Import JSON" actions
- Acceptance criteria:
  - exported file re-imports with no data loss
  - invalid files show clear errors

## A6. URL hash share mode

- Priority: P1
- Status: `todo`
- Scope:
  - encode compressed chart document into URL hash
- Acceptance criteria:
  - shared URL opens equivalent chart
  - no chart data appears in query string or server logs

## A7. Frontend CSP / dependency hygiene

- Priority: P1
- Status: `todo`
- Scope:
  - add CSP guidance and/or headers for server mode
  - pin third-party dependencies with integrity strategy
- Acceptance criteria:
  - docs specify CSP policy and dependency pinning approach

## Milestone B - Self-hosted Community Edition

Goal: private deployment suitable for associations/clubs.

## B1. Self-hosted API profile

- Priority: P1
- Status: `todo`
- Scope:
  - package API mode with SQLite/Postgres support
- Acceptance criteria:
  - deployable in one command with documented env vars

## B2. Docker compose package

- Priority: P1
- Status: `todo`
- Scope:
  - provide `docker-compose.yml` for web + api + db
- Acceptance criteria:
  - fresh deploy works from docs without manual steps

## B3. Backup and restore operations

- Priority: P1
- Status: `todo`
- Scope:
  - scripted backup/restore workflow
- Acceptance criteria:
  - restore reproduces exported chart set

## B4. Optional local authentication

- Priority: P2
- Status: `todo`
- Scope:
  - simple user auth for private installs
- Acceptance criteria:
  - write operations require authenticated session when enabled

## Milestone C - Managed SaaS

Goal: multi-tenant paid product.

## C1. Tenant/workspace data model

- Priority: P1
- Status: `todo`
- Scope:
  - isolate data by tenant/workspace
- Acceptance criteria:
  - cross-tenant access blocked by default

## C2. Auth and RBAC

- Priority: P1
- Status: `todo`
- Scope:
  - SSO/OAuth + role-based permissions
- Acceptance criteria:
  - read/write/admin roles enforced in API tests

## C3. Revision history and audit log

- Priority: P1
- Status: `todo`
- Scope:
  - immutable revisions
  - actor/action audit events
- Acceptance criteria:
  - rollback to previous revision works
  - audit events queryable per workspace

## C4. Billing-ready account model

- Priority: P2
- Status: `todo`
- Scope:
  - account tiers/limits
- Acceptance criteria:
  - usage limits enforced by plan

## Cross-cutting Engineering Backlog

## X1. API contract documentation (OpenAPI)

- Priority: P1
- Status: `todo`
- Acceptance criteria:
  - OpenAPI spec checked into repo
  - CI validates spec

## X2. CI pipeline for Python + JS tests

- Priority: P1
- Status: `todo`
- Acceptance criteria:
  - PR checks run `pytest` and `node --test`

## X3. Data migration/versioning strategy

- Priority: P2
- Status: `todo`
- Acceptance criteria:
  - chart document and DB schema versioning documented and tested

## X4. Observability baseline

- Priority: P2
- Status: `todo`
- Acceptance criteria:
  - structured logs and basic error/latency metrics available

## X5. Accessibility pass

- Priority: P2
- Status: `todo`
- Acceptance criteria:
  - keyboard support for core interactions
  - modal meets basic a11y checks
