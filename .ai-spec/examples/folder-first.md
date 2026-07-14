# Folder-First Example

## Correct

```text
src/
  auth/
    MODULE.md
    index.ts
    session/
      index.ts
      create-session.ts
      revoke-session.ts
      session.test.ts
    password-reset/
      index.ts
      request-reset.ts
      confirm-reset.ts
      password-reset.test.ts
```

Why this is correct:

- `auth` is a business capability folder.
- `session` and `password-reset` are sub-capability folders.
- Files are implementation details.
- Future behavior can be added without turning one file into a giant file.

## Incorrect

```text
src/
  auth.ts
  utils.ts
  helpers.ts
```

Problems:

- `auth.ts` will absorb unrelated authentication concerns.
- `utils.ts` and `helpers.ts` hide ownership.
- Public API surface is unclear.
- Reuse search becomes unreliable.
