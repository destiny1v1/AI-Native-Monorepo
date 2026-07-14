# AI Native Monorepo Review Checklist

## Control Plane

- [ ] `.platform/MANIFEST.yaml` exists.
- [ ] `.platform/manifests/domains.yaml` exists.
- [ ] Domain manifests exist under `domains/<domain>/manifest.yaml`.
- [ ] AI entry files require reading `.platform/MANIFEST.yaml`.

## Data Plane

- [ ] Runtime code lives under `apps/`.
- [ ] Frontend domain code lives under app-local domain folders.
- [ ] Backend domain code lives under app-local domain folders.
- [ ] Docker and deployment remain app-owned.

## Domain Routing

- [ ] Domain manifest maps frontend runtime paths.
- [ ] Domain manifest maps backend runtime paths.
- [ ] Domain manifest maps tests.
- [ ] Domain manifest maps API, permissions, events, database, and menus.
