# Backend AIDA Go Example

## Correct

```text
internal/
  domains/
    wallet/
      api/
        balance/
          handler.go
      service/
        balance/
          service.go
      repository/
        balance/
          repository.go
      entity/
        wallet/
          entity.go
      dto/
        balance/
          dto.go
      cache/
        balance/
          cache.go
      public.go
      DOMAIN.md
  shared/
    database/
    logger/
```

## Incorrect

```text
internal/
  controller/wallet_controller.go
  service/wallet_service.go
  repository/wallet_repository.go
  model/wallet.go
  dto/wallet_dto.go
```

## Go naming decision

AIDA keeps:

```text
module = folder
business action = folder
```

But Go files should use role-specific names:

```text
handler.go
service.go
repository.go
entity.go
dto.go
cache.go
```

Do not force every Go file to be `index.go`.
