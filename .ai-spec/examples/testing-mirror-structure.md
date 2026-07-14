# AIDA Testing Mirror Example

## Frontend

Source:

```text
domains/wallet/components/balance-card/index.tsx
domains/wallet/components/balance-card/index.module.scss
```

Tests and artifacts:

```text
tests/unit/wallet/components/balance-card/index.test.tsx
tests/stories/wallet/components/balance-card/index.stories.tsx
tests/mocks/wallet/balance/index.ts
tests/fixtures/wallet/balance/success.json
tests/snapshots/wallet/components/balance-card/
```

## Go Backend

Source:

```text
internal/domains/wallet/service/transfer/service.go
internal/domains/wallet/repository/balance/repository.go
internal/domains/wallet/api/transfer/handler.go
```

Mirror tests:

```text
tests/unit/wallet/service/transfer/service_test.go
tests/unit/wallet/repository/balance/repository_test.go
tests/unit/wallet/api/transfer/handler_test.go
tests/integration/wallet/transfer/transfer_test.go
```

Hybrid Go option:

```text
internal/domains/wallet/service/transfer/service.go
internal/domains/wallet/service/transfer/service_test.go
tests/integration/wallet/transfer/transfer_test.go
tests/fixtures/wallet/transfer/success.json
```

## AI default behavior

For implementation:

```text
Read:
  internal/domains/wallet/service/transfer/service.go

Do not read by default:
  service_test.go
  tests/unit/wallet/...
  tests/fixtures/wallet/...
```

For test task:

```text
Read:
  matching source path
  matching test path
```
