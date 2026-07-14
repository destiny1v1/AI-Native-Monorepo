# AGENTS.md

This repository follows **ANES: AI Native Engineering Specification**.

This file is the entry point for **Codex** and **ZCode**.

## First read

1. `.platform/MANIFEST.yaml`
2. `.ai-spec/SPEC-MANIFEST.yaml`
3. `.platform/ai/rules/architecture.md`
4. Relevant `domains/<domain>/manifest.yaml`

## Architecture

This monorepo uses Control Plane / Data Plane:

```text
Control Plane:
  .platform/
  domains/

Data Plane:
  apps/
  shared/
  packages/
```

`domains/` contains business metadata, not runtime source code.

Runtime source code lives in `apps/`.

## Workflow

When asked to modify a domain:

1. Read `.platform/MANIFEST.yaml`.
2. Locate the domain manifest.
3. Read only runtime paths declared by that domain manifest.
4. Do not scan unrelated domains.
5. Do not read tests unless the task involves tests or verification fails.
6. Keep build/deploy app-owned.
