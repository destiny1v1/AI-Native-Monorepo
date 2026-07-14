# TRAE Project Rules

# ANES AI Native Monorepo Rule

Read `.platform/MANIFEST.yaml` first.

Use Control Plane / Data Plane:

- `.platform` and `domains` are control plane.
- `apps`, `shared`, and `packages` are data plane.

`domains/` is metadata only.

Runtime code lives in `apps/`.

For domain work, read `domains/<domain>/manifest.yaml`, then only mapped runtime paths.
