# 14 — AI Native Monorepo Architecture

ANES means **AI Native Engineering Specification**.

An ANES repository is an AI Native Monorepo. It is designed around five core ideas:

- AI First.
- Domain First.
- Platform First.
- Minimum Context.
- Everything as Code.

## Control Plane and Data Plane

ANES uses a **Control Plane / Data Plane** architecture.

### Data Plane

The Data Plane contains real runnable code:

```text
apps/
  admin/      # React admin app
  web/        # React/H5 app
  api/        # Go backend app
  worker/     # Go workers, consumers, schedulers
```

The Data Plane is responsible for:

- Build.
- Docker.
- Deployment.
- Kubernetes.
- Runtime.
- CI/CD app-level packaging.

### Control Plane

The Control Plane contains project knowledge and domain metadata:

```text
.platform/     # engineering operating system
domains/       # business domain metadata, not runtime source code
```

The Control Plane is responsible for:

- AI understanding.
- Business domain mapping.
- Permissions.
- Menus.
- API contracts.
- Events.
- Database relationships.
- Ownership.
- Context routing.

## Physical Separation, Logical Domain

Frontend and backend code remain physically separated inside `apps/`, respecting React and Go ecosystems.

Business domains are logically unified through `domains/<domain>/manifest.yaml`.

Example:

```text
domains/wallet/manifest.yaml
```

declares:

```yaml
name: wallet
runtime:
  frontend:
    admin: apps/admin/src/domains/wallet
  backend:
    api: apps/api/internal/domains/wallet
    worker: apps/worker/internal/domains/wallet
```

AI first reads the business domain manifest, then reads only the runtime paths listed by that manifest.

## Recommended Root Structure

```text
platform/
  .platform/      # AI engineering platform
  .ai-spec/       # engineering constitution
  apps/           # runtime apps
  domains/        # business domain metadata
  shared/         # global shared capabilities
  packages/       # extractable libraries
  tests/          # global tests and artifacts
  scripts/        # project scripts
  docs/           # product docs
  AGENTS.md
  CLAUDE.md
  README.md
```

## Rule ANES-1401 — `.platform/MANIFEST.yaml` is the AI first-read entry

**Classification:** MUST

### Rationale

AI agents should not guess repository structure or scan source code first. The platform manifest is the repository operating-system index.

### Scope

Applies to all AI agents, CI tools, onboarding scripts, generators, review tools, and platform automation.

### How to apply

Every AI agent must read `.platform/MANIFEST.yaml` before scanning application code. The manifest points to AI rules, runtime knowledge, deployment, architecture, identity, domain manifests, shared modules, and default workflows.

### Examples

- Codex reads `AGENTS.md`, then `.platform/MANIFEST.yaml`.
- Claude Code reads `CLAUDE.md`, then `.platform/MANIFEST.yaml`.
- CI reads `.platform/MANIFEST.yaml` before affected-domain detection.

### Counterexamples

- AI scans the whole repository to discover domains.
- CI hardcodes domain paths in pipeline files.
- New tools maintain separate project maps.

### Possible Exceptions

- Very small local prototypes may use a reduced manifest, but must still have one entry file.

### Review Checklist

- Does `.platform/MANIFEST.yaml` exist?
- Does it point to domain manifests?
- Do AI entry files require reading it first?

## Rule ANES-1402 — `domains/` contains business metadata, not runtime source code

**Classification:** SHOULD

### Rationale

Putting React and Go source directly under the same domain folder is AI-friendly but complicates build, deployment, Docker, and ecosystem conventions. A metadata-only domain control plane preserves AI context while keeping runtime code in standard app locations.

### Scope

Applies to fullstack monorepos with separate frontend and backend apps.

### How to apply

Use `domains/<domain>/` for metadata:

```text
domains/wallet/
  manifest.yaml
  api.yaml
  events.yaml
  permissions.yaml
  menus.yaml
  database.yaml
  ownership.yaml
  README.md
```

Put actual React and Go code under `apps/`.

### Examples

- React wallet code: `apps/admin/src/domains/wallet`.
- Go wallet code: `apps/api/internal/domains/wallet`.
- Wallet metadata: `domains/wallet/manifest.yaml`.

### Counterexamples

- `domains/wallet/frontend` containing runtime React source and `domains/wallet/backend` containing Go source in a repository that deploys by apps.
- AI must infer runtime paths by scanning.

### Possible Exceptions

- A domain package may contain code if the repository intentionally uses domain-package builds and documents this in an ADR.
- Single-language projects may choose code-in-domain if deployment remains simple.

### Review Checklist

- Does domain metadata declare runtime paths?
- Is runnable code kept under apps?
- Can AI locate domain code from the manifest without scanning?

## Rule ANES-1403 — Apps are runtime owners

**Classification:** MUST

### Rationale

Build, Docker, Kubernetes, and deployment should follow runtime apps, not business metadata folders.

### Scope

Applies to frontend apps, backend apps, workers, Dockerfiles, Kubernetes manifests, and CI/CD packaging.

### How to apply

Each app owns its build and deployment entry. Business domain code inside the app is still organized by domain.

### Examples

- `apps/admin/Dockerfile`
- `apps/api/Dockerfile`
- `apps/api/internal/domains/wallet/service/transfer/service.go`
- `apps/admin/src/domains/wallet/pages/balance/index.tsx`

### Counterexamples

- CI tries to Docker-build `domains/wallet`.
- Kubernetes deployments map directly to metadata directories.

### Possible Exceptions

- Extracted domain services such as `wallet-api` may become apps when they have independent runtime ownership.

### Review Checklist

- Does every deployable unit live under apps?
- Does CI build apps, not metadata?
- Are domain manifests used for context and impact detection?

## Rule ANES-1404 — Domain manifests route AI context

**Classification:** MUST

### Rationale

AI should read one domain manifest to know the exact frontend, backend, tests, APIs, database, events, and permissions for a domain.

### Scope

Applies to AI implementation, review, testing, impact analysis, CI detection, documentation generation, and code generation.

### How to apply

Each domain must have `manifest.yaml` with runtime paths, ownership, dependencies, APIs, permissions, database, events, menus, and tests.

### Examples

- `domains/wallet/manifest.yaml` routes AI to `apps/admin/src/domains/wallet` and `apps/api/internal/domains/wallet`.
- CI maps a changed app path back to `wallet`.

### Counterexamples

- Domain exists in code but has no metadata.
- AI must scan `apps/admin/src/domains/*` and `apps/api/internal/domains/*` to discover mapping.

### Possible Exceptions

- Early prototype domains may start with minimal manifest and enrich before production.

### Review Checklist

- Does every domain have a manifest?
- Are runtime paths current?
- Are tests and deployment impact declared?
