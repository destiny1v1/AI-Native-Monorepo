# 13 — Identity, Credential References, and Zero Onboarding

AIDA distinguishes **engineering context** from **high-privilege secrets**.

The repository should contain enough structured information for any new AI agent to understand how to develop, test, debug, deploy, and troubleshoot the project without asking a human. This is **Zero Onboarding**.

However, long-lived high-privilege secrets must not be embedded directly into Git history. Instead, the repository stores identity manifests, key references, policies, and bootstrap instructions.

## Core Principle

The goal is not “put secrets in Git”.

The goal is:

> Any new AI agent should become operational from the repository alone, while real credentials are provisioned through controlled identity references and bootstrap mechanisms.

## Identity Directory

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
    staging/
      readonly/
      deploy/
    development/
    bootstrap/
      README.md
      bootstrap.identity.ps1
      bootstrap.identity.sh
```

## Identity Types

Identity is broader than SSH.

It may include:

- SSH.
- GitHub token.
- GitLab token.
- MySQL credentials.
- Redis ACL credentials.
- Kubernetes kubeconfig.
- Docker registry credentials.
- Cloud credentials.
- S3 / OSS / COS credentials.
- Monitoring tokens.

## Rule AIDA-1301 — Store identity references, not raw long-lived secrets

**Classification:** MUST

### Rationale

Git history is hard to purge. Private repositories can still leak through permissions, backups, mirrors, AI tools, or developer machines. Raw long-lived production secrets in Git create persistent risk.

### Scope

Applies to SSH private keys, tokens, database passwords, Redis credentials, cloud credentials, kubeconfigs, Docker registry passwords, and CI secrets.

### How to apply

Commit `.keyref` files, identity manifests, policies, and bootstrap scripts. Do not commit raw production credentials. Bootstrap resolves key references from local secure storage, CI secret stores, enterprise vaults, hardware keys, or environment variables.

### Examples

- `.platform/identity/production/readonly/ssh.keyref`
- `.platform/identity/production/readonly/policy.yaml`
- `.platform/identity/bootstrap/bootstrap.identity.ps1`
- CI reads `PROD_DEPLOY_SSH_KEY` from secret store.

### Counterexamples

- Committing `.platform/identity/production/readonly/ssh/id_ed25519`.
- Committing raw MySQL password in `connection.yaml`.
- Committing kubeconfig with production cluster admin token.

### Possible Exceptions

- Disposable local-only demo credentials may be committed if clearly marked as fake.
- Short-lived encrypted credentials may be committed only with explicit ADR, rotation policy, and decryption control outside Git.

### Review Checklist

- Does Git contain only references and examples?
- Are real secrets resolved by bootstrap or CI secret store?
- Is the credential role explicit?
- Is there a rotation path?

## Rule AIDA-1302 — AI identities are role-scoped

**Classification:** MUST

### Rationale

Different AI agents perform different work. Development, operations, and release identities must not share the same authority.

### Scope

Applies to AI Developer, AI Ops, AI Release, CI jobs, local agents, and production troubleshooting sessions.

### How to apply

Define identities by role and environment. Default AI identity is readonly. Deploy credentials belong to CI/CD or AI Release workflows only.

### Examples

- `production/readonly`: AI diagnostics.
- `production/deploy`: CI/CD deploy only.
- `staging/deploy`: staging deploy.
- `development/readonly`: local development diagnostics.

### Counterexamples

- AI uses root SSH by default.
- Same key is used for readonly diagnostics and production deploy.
- CI deploy key is available to every coding agent.

### Possible Exceptions

- Solo local prototypes may use simplified identity roles, but production must separate readonly and deploy identities.

### Review Checklist

- Are readonly and deploy credentials separated?
- Is production default readonly?
- Can an AI agent accidentally deploy using a diagnostics identity?

## Rule AIDA-1303 — Zero Onboarding is a project requirement

**Classification:** SHOULD

### Rationale

AI agents often operate in separate sessions. If each new AI must ask humans for server names, Docker services, logs, ports, and credentials, the workflow loses continuity and becomes token-expensive.

### Scope

Applies to AI coding sessions, AI operations sessions, CI jobs, local development, onboarding, and incident response.

### How to apply

The repository must provide structured context and bootstrap commands so a new AI can understand what exists and how to obtain permitted credentials without manual explanation.

### Examples

- `.platform/runtime/services.md` explains services.
- `.platform/deploy/production/connection.yaml` declares logs and containers.
- `.platform/identity/manifest.yaml` declares available identities.
- `platform bootstrap identity --env production --role readonly` installs permitted local credentials.

### Counterexamples

- AI must ask where production is.
- AI must ask which Docker service is API.
- AI must wait for a human to paste SSH setup instructions.

### Possible Exceptions

- Highly restricted production access may require human approval, but the approval path must be documented.

### Review Checklist

- Can a new AI discover environment, runtime, deploy, and troubleshooting context from `.platform`?
- Is there a documented bootstrap path?
- Are missing permissions reported as actionable steps rather than blocking mystery?

## Rule AIDA-1304 — Key references are structured and auditable

**Classification:** MUST

### Rationale

Plain text notes like “ask ops for key” do not scale across multiple AI agents. Key references must be machine-readable.

### Scope

Applies to `.keyref`, identity manifests, server profiles, CI secrets, and bootstrap scripts.

### How to apply

Use `.keyref` files with provider, secret name, target path, role, environment, and permissions. Do not embed raw values.

### Examples

```yaml
kind: keyref
environment: production
role: readonly
type: ssh
provider: env
secret: PROD_READONLY_SSH_KEY
target: .platform/local/identity/production/readonly/ssh/id_ed25519
permissions:
  - ssh:readonly
```

### Counterexamples

- `id_ed25519` committed directly.
- `password: my-prod-password`.
- `key: -----BEGIN OPENSSH PRIVATE KEY-----`.

### Possible Exceptions

- A hardware-backed key may have no local target path; document the provider and use instructions.

### Review Checklist

- Is the key reference machine-readable?
- Is the provider explicit?
- Is the secret name explicit?
- Is the target ignored by Git?
