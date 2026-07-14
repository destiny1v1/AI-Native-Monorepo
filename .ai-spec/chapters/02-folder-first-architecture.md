# 02 — Folder-First Architecture

Business capability must always be represented by folders, not files. Files are implementation details; folders are ownership and evolution boundaries.

Even if a module currently contains only one file, it must still be created as a folder when it represents a business capability.

```text
auth/
  index.ts

# Not:
auth.ts
```

## Rule AISES-0201 — Represent business capabilities as folders

**Classification:** MUST

### Rationale

Capabilities evolve. A single file that represents a business concept tends to become a giant file or dumping ground when requirements grow.

### Scope

Applies to domain modules, feature modules, bounded contexts, integration modules, workflows, and reusable business capabilities.

### How to apply

Create a folder named after the business capability. Put an index/export file, module documentation, tests, and internal implementation files inside it as needed.

### Examples

- `auth/index.ts`, `auth/session/`, `auth/password-reset/`.
- `billing/invoice/`, `billing/payment/`, `billing/tax/`.

### Counterexamples

- `auth.ts` containing login, logout, password reset, sessions, and permissions.
- `helpers.ts` containing unrelated business functions.

### Possible Exceptions

- Tiny private implementation details inside a module may remain files if they do not represent a business capability.
- Framework-mandated file conventions may be used, but business logic should still delegate to capability folders.

### Review Checklist

- Does every business capability have a folder?
- Can the folder grow without renaming public imports?
- Is the folder owned by a clear module or domain?

## Rule AISES-0202 — Do not create generic dumping-ground folders

**Classification:** MUST NOT

### Rationale

Folders named `utils`, `common`, `helper`, or `misc` hide ownership and invite unrelated code accumulation.

### Scope

Applies to all source folders unless a framework mandates a name and the folder has strict sub-ownership rules.

### How to apply

Name folders by domain capability, platform capability, or technical responsibility with clear boundaries, such as `auth/session`, `platform/date`, or `infrastructure/http`.

### Examples

- `platform/date/format.ts` for general date formatting.
- `billing/money/rounding.ts` for billing-specific money rules.

### Counterexamples

- `utils/date.ts` with mixed date rules for billing and UI.
- `common/helpers.ts` with authentication, formatting, and network code.

### Possible Exceptions

- A legacy generic folder may remain during migration if every file has an owner and a deprecation plan.
- Generated code folders may use generator-defined names if isolated.

### Review Checklist

- Can the folder name explain ownership?
- Would unrelated teams add code here?
- Is there a migration path for legacy generic folders?

## Rule AISES-0203 — Keep module public surface explicit

**Classification:** SHOULD

### Rationale

Explicit exports reduce accidental coupling and allow internal implementation to evolve.

### Scope

Applies to module entry points, package exports, public APIs, and cross-module imports.

### How to apply

Expose public capabilities through `index` or explicit export files. Keep internal files private to the module unless there is a documented reason to import them directly.

### Examples

- Other modules import from `auth`, not `auth/internal/token-store`.
- The module README lists public exports and ownership.

### Counterexamples

- Deep imports across modules into private implementation files.
- Wildcard exports that expose every internal helper.

### Possible Exceptions

- Performance-critical or framework-required imports may use direct paths if documented.
- Monorepo build constraints may require explicit subpath exports.

### Review Checklist

- Are public exports documented?
- Are internal files imported externally?
- Can internals be refactored without breaking other modules?
