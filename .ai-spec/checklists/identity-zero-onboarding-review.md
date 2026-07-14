# Identity and Zero Onboarding Review Checklist

## Zero Onboarding

- [ ] A new AI can discover environments from `.platform/identity/manifest.yaml`.
- [ ] A new AI can discover runtime services from `.platform/runtime/services.md`.
- [ ] A new AI can discover production connection metadata from `.platform/deploy/production/connection.yaml`.
- [ ] A bootstrap path exists for permitted identities.

## Secrets

- [ ] Raw long-lived production secrets are not committed.
- [ ] `.keyref` files are committed instead.
- [ ] `.platform/local/` is ignored.
- [ ] Secret providers are documented.

## Role separation

- [ ] `readonly` identity is separate from `deploy` identity.
- [ ] AI default identity is readonly.
- [ ] CI/CD owns deploy identity.
- [ ] Production deploy cannot be triggered by readonly identity.
