# 12 — AI Operations and Permission Model

AIDA defines an AI Operations model for safe AI-assisted debugging, deployment, and incident response.

Prompts alone are not security boundaries. A safe AI operations model combines:

- Prompt rules.
- System permissions.
- Git permissions.
- SSH permissions.
- CI permissions.
- Database permissions.
- Redis ACL.
- Docker and Kubernetes permissions.

## AI Roles

```text
AI Developer
  - source code read/write
  - production SSH read-only
  - database read-only when approved

AI Ops
  - SSH read-only
  - Docker read-only
  - Kubernetes read-only
  - logs and metrics read-only

AI Release
  - CI/CD trigger permissions
  - deploy through approved pipeline
  - rollback through approved pipeline
```

## Rule AIDA-1201 — AI production access is read-only by default

**Classification:** MUST

### Rationale

AI may assist operations, but should not mutate production systems directly. Read-only access enables diagnosis while preserving change control.

### Scope

Applies to SSH, Docker, Kubernetes, databases, Redis, queues, logs, metrics, and production shells.

### How to apply

Production AI access uses read-only credentials and read-only command allowlists. Write operations require explicit release workflow or human-approved break-glass process.

### Examples

- Allowed: `docker logs`, `docker ps`, `docker inspect`.
- Allowed: `journalctl`, `tail`, `grep`, `cat`, `ss`, `top`.
- Allowed: `kubectl get`, `kubectl describe`, `kubectl logs`.

### Counterexamples

- `rm`, `mv`, `cp` on production.
- `docker restart`, `docker compose up`, `docker compose down`.
- `kubectl apply`, `kubectl delete`, `kubectl exec`.
- `systemctl restart`, `reboot`, `shutdown`.

### Possible Exceptions

- AI Release may execute deploy or rollback only through CI/CD.
- Break-glass access requires human approval, audit logs, and follow-up incident record.

### Review Checklist

- Is AI access read-only by default?
- Are allowed and forbidden commands documented?
- Are write operations routed through CI/CD?

## Rule AIDA-1202 — Secrets are not committed

**Classification:** MUST NOT

### Rationale

Private repositories are still readable by AI tools and compromised developer environments. Secrets committed to Git are unsafe.

### Scope

Applies to SSH private keys, API tokens, database passwords, environment files, Kubernetes secrets, cloud credentials, and CI secrets.

### How to apply

Commit only examples and templates. Real secrets live in local ignored files, CI secret stores, secret managers, or environment-specific vaults.

### Examples

- Commit `id_ed25519.example`, not `id_ed25519`.
- Commit `production.env.example`, not `production.env`.
- CI reads `${{ secrets.PROD_SSH_KEY }}` or equivalent.

### Counterexamples

- Committing `.platform/deploy/production/ssh/id_ed25519`.
- Committing `.env.production`.
- Hardcoding passwords in `connection.yaml`.

### Possible Exceptions

- Public demo credentials for local-only fake services may be committed if clearly marked.

### Review Checklist

- Are only examples committed?
- Are real secrets gitignored?
- Does CI consume secrets from a secret store?

## Rule AIDA-1203 — Operations knowledge is structured

**Classification:** MUST

### Rationale

AI cannot operate like a senior engineer if server roles, log commands, health checks, and troubleshooting steps are only implicit knowledge.

### Scope

Applies to runtime docs, server profiles, service profiles, log commands, playbooks, health checks, rollback procedures, and monitoring.

### How to apply

Store operations knowledge under `.platform/runtime`, `.platform/deploy`, `.platform/playbooks`, `.platform/monitoring`, and `.platform/security`.

### Examples

- `.platform/runtime/services.md`
- `.platform/deploy/production/connection.yaml`
- `.platform/playbooks/redis_down.md`
- `.platform/security/readonly-ops-policy.md`

### Counterexamples

- AI must ask which service is Redis.
- Log command exists only in a chat thread.
- On-call runbooks live only on one person's laptop.

### Possible Exceptions

- Sensitive information must be referenced by secret name, not written directly.

### Review Checklist

- Can AI diagnose common incidents by reading `.platform`?
- Are operational commands declared?
- Are sensitive values excluded?

## Rule AIDA-1204 — AI troubleshooting follows read-only diagnose, local change, CI deploy

**Classification:** MUST

### Rationale

The safe AI operations loop separates diagnosis from change.

### Scope

Applies to production bug fixes, incidents, urgent patches, rollbacks, and online troubleshooting.

### How to apply

Use this workflow:

```text
read production logs/status
  -> diagnose
  -> exit production
  -> modify local code/config
  -> commit / PR
  -> CI validation
  -> CI/CD deploy or rollback
```

### Examples

- AI reads `docker compose logs api`, identifies wallet bug, fixes local domain code, CI deploys.
- AI reads MySQL slow query explain with read-only account, then proposes index migration in Git.

### Counterexamples

- SSH -> vim production code -> go build -> systemctl restart.
- SSH -> edit docker-compose -> docker compose up -d.
- MySQL console -> manual UPDATE to fix app data without approved procedure.

### Possible Exceptions

- Human-approved break-glass operations must be documented in an incident record.

### Review Checklist

- Did diagnosis avoid mutation?
- Did changes go through Git?
- Did deployment go through CI/CD?
