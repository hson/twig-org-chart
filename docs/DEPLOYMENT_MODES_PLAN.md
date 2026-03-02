# Deployment Modes Plan

## Purpose
Create one shared org-chart product that can run in three modes:

1. `oss-client`: browser-only, no backend persistence.
2. `self-hosted`: private deployment with optional backend storage.
3. `managed-saas`: multi-tenant cloud service with auth/collaboration.

The strategy is to keep one core editor/graph domain and swap storage/collaboration capabilities by mode.

## Product Principles

1. Privacy-first defaults: no server persistence unless explicitly enabled.
2. Shared domain model across all modes.
3. Feature flags over forks.
4. Progressive complexity: OSS core first, then self-hosted, then SaaS.

## Target Architecture

### Frontend

- `ui-core`
  - chart rendering
  - edit flows (add/edit/delete)
  - graph integrity checks (client-side)
  - import/export
- `storage-adapters`
  - browser adapter (local state, localStorage, file import/export)
  - URL adapter (compressed payload in URL hash)
  - API adapter (self-hosted/SaaS)
- `app-shell`
  - bootstraps mode
  - wiring/feature toggles
  - branding/deployment-specific options

### Backend

- `api-selfhosted`
  - single-tenant
  - SQLite/Postgres
  - optional local auth
- `api-saas`
  - multi-tenant
  - auth/SSO
  - RBAC
  - revisions/audit events

### Shared Domain

- stable chart document format:
  - `version`
  - `metadata`
  - `nodes[]`
- migration support for schema updates
- central graph validation rules (duplicate IDs, parent references, cycles)

## Mode Definitions

## `oss-client`

### Included

- create/edit/delete nodes
- local autosave (browser)
- JSON import/export
- SVG/PNG export
- URL sharing (hash-based)

### Excluded

- accounts
- server persistence
- multi-user collaboration

### Privacy

- no outbound data required for core use

## `self-hosted`

### Included

- all `oss-client` features
- save/load via backend API
- private deployment (local network or private cloud)
- optional authentication

### Ops

- Docker compose deployment profile
- backup/restore guidance

## `managed-saas`

### Included

- all self-hosted features
- accounts/SSO
- workspace/tenant model
- role-based permissions
- revision history and audit trail

### Commercial

- billing integration hooks
- admin controls and quotas

## Security & Compliance Baseline

Apply in every mode where relevant:

1. Escape/sanitize rendered node content (XSS prevention).
2. Request size and field-length limits.
3. Strict schema validation for writes.
4. Disable debug mode outside development.
5. CSP and dependency pinning.
6. Data export and deletion workflows (especially SaaS).

## Implementation Phases

## Phase 1: OSS Core

Goal: publish a privacy-safe open source baseline.

Deliverables:

- browser-first storage adapter
- file import/export flows
- URL-share support (hash-based)
- security hardening (render/input sanitization)
- public docs and examples

## Phase 2: Self-hosted

Goal: make association/club deployment easy and private.

Deliverables:

- API storage adapter
- self-hosted backend profile
- Docker compose package
- backup/restore docs
- optional local auth

## Phase 3: SaaS Foundation

Goal: support paid multi-tenant usage.

Deliverables:

- auth + tenant model
- RBAC
- revision history/audit logging
- billing-ready account model
- production observability

## Success Metrics

### OSS

- adoption (stars/downloads/deploys)
- active usage of import/export and URL sharing

### Self-hosted

- successful installs
- active deployments after 30 days

### SaaS

- workspace creation
- active collaborators
- conversion to paid plans
