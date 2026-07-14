# Identity Bootstrap

Bootstrap resolves identity references into local ignored files or CI runtime credentials.

## Local

```powershell
.platform/identity/bootstrap/bootstrap.identity.ps1 -Environment production -Role readonly
```

## CI

CI reads secrets from the CI secret store and writes them only to ephemeral runtime files.

## Rule

Bootstrap may create local credential files under `.platform/local/`, but `.platform/local/` must be ignored by Git.
