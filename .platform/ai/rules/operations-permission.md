# AI Operations Permission Rules

Production is a source of truth, not a source of change.

Allowed by default:

- read logs
- read status
- inspect containers
- inspect Kubernetes resources
- read metrics

Forbidden by default:

- edit production files
- restart services
- mutate databases
- mutate Redis
- deploy manually over SSH
- bypass CI/CD
