# Identity Example

```text
.platform/
  identity/
    manifest.yaml
    production/
      readonly/
        ssh.keyref
        mysql.keyref
        redis.keyref
        docker.keyref
        kubernetes.keyref
        policy.yaml
      deploy/
        ssh.keyref
        policy.yaml
    bootstrap/
      bootstrap.identity.ps1
      bootstrap.identity.sh
  local/                    # ignored
    identity/
      production/
        readonly/
          ssh/
            id_ed25519
```

The repository contains references and policies.

The actual resolved key lives under `.platform/local/`, which is ignored by Git.
