# AI Production Bugfix Workflow

1. Read `.platform/runtime/*`.
2. Read `.platform/deploy/<environment>/connection.yaml`.
3. Use read-only production commands to collect evidence.
4. Exit production.
5. Modify local source code.
6. Commit / open PR.
7. CI validates.
8. CI/CD deploys or rolls back.

Never edit production directly.
