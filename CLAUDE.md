# CLAUDE.md

This repository follows **ANES: AI Native Engineering Specification**.

This file is the entry point for **Claude Code**.

@.platform/MANIFEST.yaml
@.ai-spec/SPEC-MANIFEST.yaml
@.ai-spec/chapters/14-ai-native-monorepo-architecture.md

## Control Plane / Data Plane

Control Plane:

- `.platform/`
- `domains/`

Data Plane:

- `apps/`
- `shared/`
- `packages/`

Domain metadata lives under `domains/<domain>/`.
Runtime code lives under `apps/`.

Always read the domain manifest before reading runtime source code.
