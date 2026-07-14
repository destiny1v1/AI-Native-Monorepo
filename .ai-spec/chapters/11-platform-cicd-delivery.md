# 11 — Platform, CI/CD, and Domain-Aware Delivery

AIDA treats CI/CD as part of the architecture, not as an afterthought.

AI Coding, architecture, CI/CD, tests, deployment, monitoring, and operations must be designed as one system.

## First Principle

CI/CD follows the same principles as source code:

- AI First
- Domain First
- Context Isolation
- Convention over Configuration
- Minimum Context Principle

## Domain-Aware CI/CD

Traditional pipelines rebuild and retest the entire repository on every change.

AIDA pipelines start with **Detect**:

```text
git diff
  -> affected apps
  -> affected domains
  -> affected shared modules
  -> affected tests
  -> affected platform config
```

Then CI runs only the relevant checks unless a global dependency changes.

## Evolution Strategy

### Phase 1 — Modular Monolith Deployment

Recommended default:

- One Go backend service.
- One React Admin.
- One React Web.
- One Docker Compose stack.
- One GitHub Actions or GitLab CI pipeline.
- CI detects changed domains and runs affected checks.
- Final build may still produce one backend image and one frontend image.

This keeps complexity low while preserving future service extraction.

### Phase 2 — Domain Service Deployment

When a domain truly needs independent scaling or release cadence:

- Extract it into `wallet-api`, `order-api`, `risk-api`, etc.
- Give it an independent image.
- Deploy independently through Kubernetes, Docker Compose, or another orchestrator.
- Keep public contracts and domain ownership unchanged.

## Rule AIDA-1101 — CI starts with affected scope detection

**Classification:** MUST

### Rationale

Running all checks for every change wastes time and increases AI feedback latency. Domain-aware detection keeps CI aligned with AIDA context boundaries.

### Scope

Applies to CI pipelines, local validation scripts, AI review, tests, linting, builds, deployment planning, and architecture validation.

### How to apply

The first CI step must detect affected domains, apps, shared modules, platform files, and tests from Git diff. All later steps must use this detection result unless the change is global.

### Examples

- Change in `domains/wallet` triggers wallet checks.
- Change in `internal/domains/order` triggers order backend checks.
- Change in `shared` may trigger all dependent domains.
- Change in `.platform` triggers platform validation.

### Counterexamples

- Always rebuilding every Docker image for a single domain change.
- Running all domain tests because one component changed.
- AI reviewing the whole repository instead of affected domains.

### Possible Exceptions

- Release branches may run full validation.
- Security patches may run full validation.
- Shared infrastructure changes may trigger full validation.

### Review Checklist

- Does CI detect changed scope first?
- Are downstream checks driven by affected scope?
- Are global triggers documented?

## Rule AIDA-1102 — CI includes architecture validation, not only linting

**Classification:** MUST

### Rationale

Linting cannot detect architecture erosion such as cross-domain deep imports, direct infrastructure access, giant files, duplicate services, or wrong ownership.

### Scope

Applies to CI, pull requests, AI-generated patches, and release gates.

### How to apply

CI must run architecture validation for:

- Cross-domain internal imports.
- Direct infrastructure access from domains.
- Giant files and oversized functions.
- Generic dumping-ground folders.
- Test artifact placement.
- Secret leaks.
- Public API boundary violations.

### Examples

- Fail when `wallet` imports `order/internal`.
- Fail when domain code imports Redis directly instead of shared infrastructure.
- Fail when `service.go` grows beyond project budget.

### Counterexamples

- Passing CI because formatting is correct while domain boundaries are broken.
- Allowing `WalletManager`, `WalletHelper`, and `WalletUtils` duplicates.

### Possible Exceptions

- Migration exceptions require a waiver with owner and expiration.
- Generated code may be excluded from complexity budgets.

### Review Checklist

- Does CI check architecture rules?
- Are violations blocking by default?
- Are waivers explicit and time-boxed?

## Rule AIDA-1103 — Deployment configuration is declarative

**Classification:** MUST

### Rationale

AI, humans, and CI/CD should consume the same deployment knowledge. IP addresses, commands, log paths, and service names must not live only in someone's memory.

### Scope

Applies to server profiles, Docker Compose, Kubernetes, deployment commands, log commands, health checks, rollback commands, and service metadata.

### How to apply

Describe environments and services through structured files under `.platform/deploy/<environment>/`, especially `connection.yaml` and `services/<service>/index.yaml`.

### Examples

- `.platform/deploy/production/connection.yaml`
- `.platform/deploy/production/services/api/index.yaml`
- `.platform/deploy/production/services/redis/index.yaml`

### Counterexamples

- Server folder named by IP address.
- Deployment commands only documented in chat.
- AI must ask which Docker container contains the API.

### Possible Exceptions

- Secrets must not be committed; use placeholders and secret managers.
- Emergency runbooks may document manual commands but must still reference structured profiles.

### Review Checklist

- Can AI understand deployment by reading `.platform`?
- Are servers named by role/environment rather than IP?
- Are commands and logs declared?
- Are secrets excluded?

## Rule AIDA-1104 — Production is Source of Truth, not Source of Change

**Classification:** MUST

### Rationale

AI may need to observe production to diagnose problems, but production must not become a place where AI directly edits code or mutates state outside the release process.

### Scope

Applies to SSH, database access, Redis access, Docker, Kubernetes, production debugging, incident response, deploys, rollbacks, and hotfixes.

### How to apply

Production may be read, observed, and diagnosed. Code and configuration changes must be made in Git and deployed through CI/CD. Production changes bypassing Git and CI/CD are forbidden by default.

### Examples

- AI SSHes read-only, checks logs, exits, modifies local code, opens PR, CI deploys.
- AI reads MySQL with a read-only account.
- AI uses `docker logs` and `docker inspect`, not `docker restart`.

### Counterexamples

- SSH into production and edit `service.go` with `vim`.
- Run `docker compose up -d` manually from an AI session.
- Run `UPDATE`, `DELETE`, `DROP`, or Redis `FLUSHALL` from AI troubleshooting.

### Possible Exceptions

- Break-glass emergency access requires human approval, audit logging, and follow-up remediation.
- Release AI may trigger approved rollback through CI/CD, not by arbitrary shell mutation.

### Review Checklist

- Was production used only as truth/diagnostic source?
- Did all changes flow through Git and CI/CD?
- Were any write operations explicitly approved and audited?

## Rule AIDA-1105 — Database migrations are domain-owned

**Classification:** SHOULD

### Rationale

A single global migration directory becomes unmanageable and forces AI to scan unrelated migrations.

### Scope

Applies to SQL migrations, schema changes, seed data, and domain-owned database evolution.

### How to apply

Prefer domain-owned migrations where tooling supports it.

### Examples

- `domains/wallet/migration/001_init.sql`
- `domains/order/migration/002_status.sql`
- `internal/domains/wallet/migration/001_balance.sql`

### Counterexamples

- `migrations/001.sql` through `migrations/2000.sql` with no domain ownership.

### Possible Exceptions

- Some migration tools require a global directory; in that case, encode domain in filename and maintain a domain index.
- Cross-domain schema migrations require an ADR.

### Review Checklist

- Is the migration owned by a domain?
- Can AI find related migrations without scanning all migrations?
- Is cross-domain data ownership documented?

## Rule AIDA-1106 — API specifications are domain-owned

**Classification:** SHOULD

### Rationale

A single huge OpenAPI file becomes impossible for AI to read efficiently.

### Scope

Applies to OpenAPI, RPC schemas, event contracts, SDK definitions, and API documentation.

### How to apply

Store API contracts near the owning domain and merge them only for publication.

### Examples

- `domains/wallet/openapi/openapi.yaml`
- `domains/order/openapi/openapi.yaml`
- `.platform/pipelines/scripts/merge-openapi`

### Counterexamples

- One 50,000-line `swagger.yaml` for all domains.

### Possible Exceptions

- Public gateway publication may produce a generated combined API artifact.

### Review Checklist

- Is the API contract domain-owned?
- Can AI read only the relevant domain API?
- Is merged documentation generated rather than hand-maintained?
