# MQ Backlog

## Read first

- `.platform/runtime/services.md`
- `.platform/deploy/production/connection.yaml`

## Allowed read-only commands

- logs
- status
- inspect

## Forbidden

- restart
- delete
- write
- mutate

## Workflow

Diagnose read-only, then fix through Git and CI/CD.
