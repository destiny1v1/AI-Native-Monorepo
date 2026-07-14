# Backend Domain Review Checklist

## Domain Placement

- [ ] Backend business code is inside `internal/domains/<domain>` or `domains/<domain>/backend`.
- [ ] The change does not add root-level business `controller`, `service`, `repository`, `dao`, `model`, `dto`, or `cache` folders.
- [ ] Business actions are represented as folders.
- [ ] Go files use role-specific names such as `handler.go`, `service.go`, `repository.go`, `entity.go`, or `dto.go`.

## Context Isolation

- [ ] AI started from the current backend domain.
- [ ] AI did not scan unrelated domains by default.
- [ ] Any scope expansion is justified.
- [ ] Relevant shared modules were inspected only when needed.

## Public API Boundary

- [ ] Cross-domain calls use `public.go`, documented interfaces, events, or contracts.
- [ ] No domain imports another domain's internal repository, service, cache, DTO internals, or entity internals.
- [ ] New public contracts are documented.

## App and Shared

- [ ] App/router/bootstrap code only wires dependencies and routes requests.
- [ ] Business logic remains in domains.
- [ ] Shared code is domain-neutral infrastructure.
