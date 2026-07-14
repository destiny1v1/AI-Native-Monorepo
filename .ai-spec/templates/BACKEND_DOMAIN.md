# Backend Domain Record: <Domain Name>

## Identity

- Domain ID:
- Backend path: `internal/domains/<domain>` or `domains/<domain>/backend`
- Owner:
- Status: proposed | active | deprecated | removed

## Purpose

One sentence describing the backend business capability this domain owns.

## Standard Go Structure

```text
<domain>/
  api/
    <action>/
      handler.go
  service/
    <action>/
      service.go
  repository/
    <action>/
      repository.go
  entity/
    <entity>/
      entity.go
  dto/
    <action>/
      dto.go
  cache/
    <concept>/
      cache.go
  public.go
  DOMAIN.md
```

## Public API

Cross-domain access must go through `public.go`, documented interfaces, or domain events.

| Capability | Type | Contract | Stability | Notes |
|---|---|---|---|---|
| | | | | |

## AI Context Boundary

Default AI scope:

- This domain directory
- Relevant backend shared modules only when needed
- Relevant app/router/bootstrap files only when routing or wiring changes
- `.ai-spec` core rules
