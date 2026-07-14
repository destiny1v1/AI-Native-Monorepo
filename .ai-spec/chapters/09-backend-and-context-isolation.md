# 09 — AIDA Backend and Context Isolation

Backend systems need domain-first architecture even more than frontend systems.

Traditional backend folders such as `controller/`, `service/`, `repository/`, `dao/`, `model/`, `dto/`, `cache/`, `consumer/`, `producer/`, `router/`, and `middleware/` force AI assistants to scan many unrelated layers for a single business change. This causes token explosion and increases duplicate services, duplicate repositories, and misplaced logic.

AIDA backend architecture organizes code by business domain first, then by role inside the domain.

## First Principle

The first architecture principle is **Context Isolation**.

For a domain task, AI must start from the current domain and expand scope only with a reason.

## Recommended Go Backend Shape

```text
cmd/
  api/
    main.go

internal/
  domains/
    wallet/
      api/
        balance/
          handler.go
        transfer/
          handler.go
      service/
        balance/
          service.go
        transfer/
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
    middleware/
    transport/
```

## Fullstack Shape

```text
apps/
  admin/
  web/
  api/

domains/
  wallet/
  user/
  order/
  risk/

shared/
  frontend/
    ui/
    hooks/
    utils/
  backend/
    database/
    logger/
    transport/
```

## Rule AIDA-0901 — Backend code is organized by Domain first

**Classification:** MUST

### Rationale

A backend business change usually touches handler, service, repository, DTO, entity, cache, events, and tests together. Splitting these into root-level technical folders forces AI to scan the whole backend.

### Scope

Applies to backend business code, including API handlers, services, repositories, entities, DTOs, value objects, cache, consumers, producers, schedulers, events, constants, config, and domain utilities.

### How to apply

Place business-specific backend code under the owning domain, such as `internal/domains/wallet/` or `domains/wallet/backend/`. Inside the domain, organize by role and business action.

### Examples

- `internal/domains/wallet/api/balance/handler.go`
- `internal/domains/wallet/service/transfer/service.go`
- `internal/domains/order/repository/query/repository.go`

### Counterexamples

- `internal/controller/wallet_controller.go`
- `internal/service/wallet_service.go`
- `internal/repository/wallet_repository.go`

### Possible Exceptions

- Cross-cutting middleware, database adapters, logging, tracing, and generic transport code belong in `internal/shared/` or `shared/backend/`.
- Legacy backends may migrate gradually with an ADR and migration plan.

### Review Checklist

- Is the code backend business logic?
- If yes, is it inside the owning domain?
- Did the change avoid root-level technical buckets for business code?
- Can AI inspect one domain instead of the entire backend?

## Rule AIDA-0902 — One backend business action is one folder

**Classification:** MUST

### Rationale

Large files such as `wallet_service.go` or `order_handler.go` grow into thousands of lines. A business action folder gives AI a predictable and small context boundary.

### Scope

Applies to handlers, services, repositories, DTOs, cache modules, consumers, producers, schedulers, and event handlers.

### How to apply

Create a folder for each business action under the role directory. Put the role-specific file inside that action folder.

### Examples

- `wallet/api/balance/handler.go`
- `wallet/service/balance/service.go`
- `wallet/repository/balance/repository.go`
- `order/service/settlement/service.go`

### Counterexamples

- `wallet/api.go` containing balance, transfer, history, and settlement handlers.
- `order_service.go` containing create, cancel, query, refund, and settlement logic.

### Possible Exceptions

- Tiny domains may temporarily keep a small role file if it is below the project complexity budget and has only one responsibility.
- Generated code may use generator-defined structure if wrapped by a domain action folder.

### Review Checklist

- Does each business action have a folder?
- Is the file small enough for focused review?
- Can AI locate the exact action without scanning unrelated actions?

## Rule AIDA-0903 — Go files use role-specific names, not universal `index.go`

**Classification:** SHOULD

### Rationale

TypeScript commonly benefits from `index.ts` entry files. Go tooling and developer experience benefit from semantic file names such as `handler.go`, `service.go`, `repository.go`, `entity.go`, `dto.go`, and `cache.go`.

### Scope

Applies to Go backend files inside domain role folders.

### How to apply

Keep “module = folder” and “business action = folder”, but name Go files according to their responsibility.

### Examples

- `api/balance/handler.go`
- `service/balance/service.go`
- `repository/balance/repository.go`
- `entity/wallet/entity.go`
- `dto/transfer/dto.go`
- `cache/balance/cache.go`

### Counterexamples

- Every Go file named `index.go`.
- `wallet_balance_final_new.go`.
- `common.go` containing unrelated responsibilities.

### Possible Exceptions

- `doc.go` may be used for package documentation.
- `public.go` may be used as the domain public API entry point.
- Test files follow Go conventions such as `service_test.go`.

### Review Checklist

- Does the file name reveal its role?
- Does the folder name reveal the business action?
- Does the structure respect Go tooling and developer expectations?

## Rule AIDA-0904 — Cross-Domain access uses Public API only

**Classification:** MUST

### Rationale

Directly importing another domain's repository, service internals, cache, DTO internals, or entity internals destroys context isolation and forces AI to understand multiple domains at once.

### Scope

Applies to frontend imports, Go imports, service calls, events, DTO reuse, repository access, cache access, and domain-to-domain communication.

### How to apply

Expose stable cross-domain capabilities through a domain public entry file such as frontend `index.ts`, backend `public.go`, a documented interface, an application service, or an event contract.

### Examples

- Frontend imports from `domains/user`.
- Backend `order` calls wallet through `wallet/public.go`.
- `risk` consumes a documented `wallet.balance_changed` event.

### Counterexamples

- `order` imports `internal/domains/wallet/repository/balance`.
- `activity` imports `wallet/cache/balance` directly.
- One domain mutates another domain's entity state directly.

### Possible Exceptions

- Shared contracts may live in `internal/shared/contracts` when multiple domains need a neutral contract.
- Temporary migration deep imports require an exception record with an expiration date.

### Review Checklist

- Does the dependency cross a domain boundary?
- If yes, does it use a public API or event contract?
- Is any deep import documented as a temporary exception?

## Rule AIDA-0905 — AI default scope is current Domain plus relevant Shared only

**Classification:** MUST

### Rationale

Unbounded repository scanning creates token explosion, increases cost, slows iteration, and increases accidental modifications to unrelated code.

### Scope

Applies to frontend, backend, fullstack, tests, refactors, bug fixes, feature work, and reviews.

### How to apply

Identify the current domain first. Read that domain before reading global folders. Expand scope only when an import, route, public API, test, ADR, or failing verification requires it.

### Examples

- Wallet backend balance bug: read `internal/domains/wallet` first.
- User frontend table change: read `domains/user` first.
- Shared button bug: read `shared/frontend/ui/button` first.

### Counterexamples

- Reading all domains before editing wallet.
- Searching every repository file before checking the current domain.
- Modifying user code while working on wallet without a stated dependency reason.

### Possible Exceptions

- Architecture audits, large migrations, dependency-cycle analysis, and security reviews may require wider scans.
- Full-repo scans must be explicitly declared and justified.

### Review Checklist

- Was the current domain identified?
- Did investigation start inside that domain?
- Was every scope expansion justified?
- Was unrelated context avoided?

## Rule AIDA-0906 — Apps, routers, and shared code do not own business logic

**Classification:** MUST

### Rationale

If apps, routers, middleware, bootstrap files, or shared helpers own business logic, AI cannot identify the true owner and will duplicate behavior across apps or services.

### Scope

Applies to `apps/`, `cmd/`, routers, dependency injection, HTTP server setup, middleware, shared utilities, shared backend infrastructure, and shared frontend utilities.

### How to apply

Keep apps and routers limited to bootstrapping, routing, layout composition, providers, dependency wiring, and lifecycle. Keep shared code domain-neutral. Put business logic in the owning domain.

### Examples

- `cmd/api/main.go` wires router and domain handlers.
- `apps/admin` renders a domain page.
- `internal/shared/database` provides database primitives without wallet business rules.

### Counterexamples

- Wallet balance calculation inside `router.go`.
- Order refund rules inside `cmd/api/main.go`.
- `shared/utils/wallet_balance.go`.

### Possible Exceptions

- App-specific request adaptation may live near the router if it contains no business rules.
- A domain concept may be promoted to shared only after its business meaning is removed or formalized as a neutral contract.

### Review Checklist

- Is business logic inside a domain rather than app/bootstrap/shared?
- Does app code only compose, route, and wire dependencies?
- Is shared code truly domain-neutral?
