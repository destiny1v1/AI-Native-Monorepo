# AI Operations Permission Review Checklist

## Production access

- [ ] AI production access is read-only by default.
- [ ] SSH key roles are separated: readonly, deploy, staging, development.
- [ ] Allowed commands are documented.
- [ ] Forbidden commands are documented.

## Secrets

- [ ] No private key is committed.
- [ ] No real `.env` file is committed.
- [ ] CI uses secret stores.

## Workflow

- [ ] AI diagnoses production read-only.
- [ ] AI changes code locally.
- [ ] Git is the only source of code change.
- [ ] CI/CD is the only path to production.
