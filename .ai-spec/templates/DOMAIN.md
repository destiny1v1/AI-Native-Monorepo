# Domain Record: <Domain Name>

## Identity

- Domain ID:
- Path: `domains/<domain>`
- Owner:
- Status: proposed | active | deprecated | removed

## Purpose

One sentence describing the business capability this domain owns.

## Owns

-

## Does Not Own

-

## Standard Structure

```text
domains/<domain>/
  page/
    index.tsx
    index.module.scss
  components/
  hooks/
    index.ts
  api/
    index.ts
  types/
    index.ts
  constants/
    index.ts
  utils/
    index.ts
  store/
    index.ts
  config/
    index.ts
  assets/
  index.ts
  DOMAIN.md
```

## Public API

All cross-domain access must go through:

```text
domains/<domain>/index.ts
```

| Export | Type | Stability | Notes |
|---|---|---|---|
| | | | |

## Allowed Shared Dependencies

-

## Forbidden Dependencies

-

## Routes / Apps

| App | Route | Entry |
|---|---|---|
| | | |

## AI Context Boundary

Default AI scope for this domain:

- `domains/<domain>/`
- Relevant `shared/` modules only when needed
- Relevant `apps/<app>/` route files only when needed

Do not scan unrelated domains unless the reason is documented.

## ADR Links

-

## Review Notes

-
