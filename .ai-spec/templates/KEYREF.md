# Key Reference Template

```yaml
kind: keyref
version: 1
environment: production
role: readonly
type: ssh
provider: env
secret: PROD_READONLY_SSH_KEY
target: .platform/local/identity/production/readonly/ssh/id_ed25519
permissions:
  - ssh:readonly
rotation:
  owner: ops
  interval_days: 90
```
