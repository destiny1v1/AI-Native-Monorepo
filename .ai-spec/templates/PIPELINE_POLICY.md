# Pipeline Policy Template

## Required stages

```text
detect
  -> architecture validation
  -> affected lint
  -> affected tests
  -> build
  -> package
  -> deploy preview/staging
  -> smoke test
  -> production approval
  -> canary
  -> monitor
  -> rollback if needed
```

## Domain-aware rule

CI must detect affected domains before running expensive checks.

## Deployment rule

Production deployments must go through CI/CD. Direct production mutation is forbidden by default.
