# Domain Manifest Template

```yaml
version: 1
name: wallet
display_name: Wallet
description: Wallet domain metadata.

owner:
  team: wallet-team
  contact: wallet@example.com

runtime:
  frontend:
    admin: apps/admin/src/domains/wallet
    web: apps/web/src/domains/wallet
  backend:
    api: apps/api/internal/domains/wallet
    worker: apps/worker/internal/domains/wallet

tests:
  frontend: tests/frontend/wallet
  backend: tests/backend/wallet
  integration: tests/integration/wallet

api:
  openapi: domains/wallet/api.yaml

database:
  manifest: domains/wallet/database.yaml

events:
  manifest: domains/wallet/events.yaml

permissions:
  manifest: domains/wallet/permissions.yaml

menus:
  manifest: domains/wallet/menus.yaml

deploy:
  services:
    - api
    - admin

context_policy:
  default_read:
    - domains/wallet/manifest.yaml
    - apps/admin/src/domains/wallet
    - apps/api/internal/domains/wallet
  avoid_by_default:
    - tests
    - unrelated domains
```
