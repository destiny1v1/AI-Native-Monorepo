# Incident Playbook: <Incident Name>

## Symptoms

-

## Read-only commands

-

## Forbidden commands

- restart
- delete
- write
- mutate

## Diagnosis steps

1.
2.
3.

## Fix workflow

```text
diagnose production read-only
  -> change local code/config
  -> commit
  -> CI
  -> deploy/rollback through CI/CD
```
