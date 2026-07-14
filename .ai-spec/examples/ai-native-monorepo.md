# AI Native Monorepo Example

## Control Plane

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

## Data Plane

```text
apps/admin/src/domains/wallet/
  pages/
  components/
  hooks/
  api/

apps/api/internal/domains/wallet/
  api/
  service/
  repository/
  entity/
  dto/
```

AI flow:

```text
read .platform/MANIFEST.yaml
  -> locate wallet in domains/wallet/manifest.yaml
  -> read only mapped runtime paths
  -> modify app code
  -> run affected tests
```
