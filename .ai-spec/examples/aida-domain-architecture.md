# AIDA Domain Architecture Example

## Correct

```text
apps/
  admin/
    routes/
      user.tsx

domains/
  user/
    page/
      index.tsx
      index.module.scss
    components/
      user-table/
        index.tsx
        index.module.scss
      user-form/
        index.tsx
        index.module.scss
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
    index.ts
    DOMAIN.md

shared/
  ui/
    button/
      index.tsx
  network/
    http-client/
      index.ts
```

AI working on user management should first read:

```text
domains/user/
shared/ui/button/ only if used
apps/admin/routes/user.tsx only if routing changes
```

## Incorrect

```text
src/
  api/user.ts
  hooks/useUser.ts
  components/UserTable.tsx
  types/user.ts
  utils/user.ts
  pages/UserPage.tsx
```

Problems:

- AI must scan multiple root-level technical folders.
- Deleting the user feature requires deleting files from many places.
- Domain ownership is unclear.
- Token usage grows with project size.
