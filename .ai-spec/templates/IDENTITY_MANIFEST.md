# Identity Manifest Template

```yaml
version: 1
project: platform

principles:
  zero_onboarding: true
  production_source_of_truth: true
  production_source_of_change: false
  raw_long_lived_secrets_in_git: false

environments:
  production:
    roles:
      readonly:
        description: AI diagnostics only.
        allowed:
          - ssh:readonly
          - docker:readonly
          - mysql:readonly
          - redis:readonly
          - kubernetes:readonly
      deploy:
        description: CI/CD deployment only.
        allowed:
          - ci:deploy
          - ci:rollback
  staging:
    roles:
      readonly: {}
      deploy: {}

bootstrap:
  command: platform bootstrap identity
  providers:
    - env
    - local-secure-store
    - vault
    - ci-secrets
```
