# CI/CD Review Checklist

## Scope detection

- [ ] CI detects affected domains, apps, shared modules, tests, and platform files.
- [ ] Full validation is triggered only for global changes or release branches.

## Architecture validation

- [ ] Cross-domain internal imports are blocked.
- [ ] Direct infrastructure access from domains is blocked or justified.
- [ ] File size and complexity budgets are checked.
- [ ] Test artifacts are isolated.
- [ ] Secrets are checked.

## Build and deploy

- [ ] Phase 1 modular monolith build is supported.
- [ ] Domain service extraction path is documented.
- [ ] Production deploy goes through CI/CD only.
- [ ] Rollback path is documented and tested.
