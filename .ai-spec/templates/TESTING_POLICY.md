# Testing Policy

## Default Mode

This project uses AIDA Testing Isolation.

Default recommendation:

- Heavy test artifacts live under `tests/`.
- Unit tests may use Mirror Mode or Hybrid Mode by project decision.
- AI does not read tests by default.

## Mirror Mode

Use when maximizing AI context isolation:

```text
source: domains/wallet/components/balance-card/index.tsx
test:   tests/unit/wallet/components/balance-card/index.test.tsx

source: internal/domains/wallet/service/transfer/service.go
test:   tests/unit/wallet/service/transfer/service_test.go
```

## Hybrid Mode

Use when ecosystem compatibility matters:

- Small Go unit tests may be colocated as `*_test.go`.
- Small component tests may be colocated only if the team accepts the context cost.
- Integration, E2E, mocks, fixtures, stories, and snapshots still belong under `tests/`.

## AI Rule

AI must not read tests unless:

1. The user asks for tests.
2. A test is failing.
3. The test is the only behavior contract.
4. Verification requires it.
