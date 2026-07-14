# 08 — AIDA: AI-Driven Domain Architecture

AIDA means **AI-Driven Domain Architecture**.

AIDA is a domain-first architecture designed for long-term software maintenance with deep AI coding participation. It optimizes not only for human readability, but also for AI context control, predictable file placement, safe refactoring, and low-token development workflows.

## Core Architecture

AIDA projects SHOULD use three top-level layers:

```text
apps/
  admin/
  web/
  mobile/

domains/
  user/
  wallet/
  order/
  game/
  activity/
  statistics/
  risk/
  system/

shared/
  ui/
  hooks/
  utils/
  network/
  storage/
  config/
  theme/
```

## Domain Standard Shape

Each business domain is a self-contained module:

```text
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
      user-filter/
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
    assets/
    index.ts
    DOMAIN.md
```

## Why AIDA Exists

Traditional technical-type folder structures such as `api/`, `hooks/`, `components/`, `utils/`, `types/`, and `stores/` at the project root force AI assistants to scan many unrelated folders for a single business task.

For example, adding a wallet balance page may require scanning root-level `api`, `hooks`, `types`, `stores`, `components`, `utils`, and `pages`, which can quickly explode context size.

AIDA makes the default search scope predictable:

```text
Task: wallet feature
Default AI scope:
  domains/wallet/
  shared/ only when needed
  apps/<app>/ routing only when needed
```

The goal is to reduce token usage, reduce unrelated context, and reduce accidental cross-domain changes.

## Rule AIDA-0801 — Organize by business domain, not technical type

**Classification:** MUST

### Rationale

Business change usually touches page, API, hooks, types, styles, state, and components together. Splitting these by technical type forces AI and humans to search across the whole project.

### Scope

Applies to business features, pages, workflows, domain components, domain hooks, domain API clients, domain types, domain constants, domain stores, and domain utilities.

### How to apply

Create or update business code inside `domains/<domain>/`. Keep domain-specific page, components, hooks, API, types, constants, utils, store, assets, and config inside that domain.

### Examples

- `domains/user/page/index.tsx`
- `domains/user/api/index.ts`
- `domains/user/components/user-table/index.tsx`
- `domains/wallet/hooks/index.ts`

### Counterexamples

- `src/api/user.ts`
- `src/hooks/useUser.ts`
- `src/components/UserTable.tsx`
- `src/types/user.ts`

### Possible Exceptions

- App-level bootstrapping belongs in `apps/`.
- Truly domain-neutral reusable capabilities belong in `shared/`.
- Legacy projects may migrate gradually with an ADR and migration checklist.

### Review Checklist

- Is the code business-specific?
- If yes, is it inside `domains/<domain>/`?
- Did the change avoid root-level technical buckets such as `api`, `hooks`, `types`, and `utils`?
- Can the domain be deleted as a coherent unit?

## Rule AIDA-0802 — Each Domain must be self-contained

**Classification:** MUST

### Rationale

A self-contained domain reduces token usage, makes ownership clear, enables safe deletion, and prevents AI from scattering files across unrelated folders.

### Scope

Applies to all files needed to implement a domain capability, including page, components, hooks, API, types, constants, utils, store, styles, assets, and config.

### How to apply

Place domain-specific implementation inside the domain directory. Use `shared/` only for truly reusable, domain-neutral capabilities.

### Examples

- Delete `domains/user/` to remove the user domain.
- Add a user-only formatter to `domains/user/utils/index.ts`, not `shared/utils`.
- Add a wallet-only table to `domains/wallet/components/wallet-table/`.

### Counterexamples

- User page in `pages/user`, user API in `api/user`, user types in `types/user`, user hooks in `hooks/user`.
- Putting user-only code in `shared/utils` because it might be useful someday.

### Possible Exceptions

- Cross-domain contracts may live in `shared/contracts` only when multiple domains genuinely depend on the same neutral contract.
- Generated API clients may live in a generated area but must be wrapped by the owning domain API.

### Review Checklist

- Are all domain-specific files inside one domain directory?
- Are domain-only helpers kept out of `shared/`?
- Can another AI agent locate all domain code without scanning the entire project?

## Rule AIDA-0803 — AI default context is current Domain + relevant Shared only

**Classification:** MUST

### Rationale

AI scanning the entire project causes token explosion, slower work, and more accidental edits. AIDA limits default context to the smallest useful scope.

### Scope

Applies to AI investigation, feature implementation, bug fixing, refactoring, and review.

### How to apply

For a domain task, AI must first inspect only:

1. `domains/<current-domain>/`
2. Relevant `shared/` modules only when imported or needed
3. Relevant `apps/<app>/` route or entry files only when routing or app integration is required
4. `.ai-spec/` rules and the project knowledge graph

AI MUST NOT scan the entire repository by default. Expanding scope requires a stated reason.

### Examples

- Wallet task: inspect `domains/wallet`, then `shared/ui/button` if the wallet page uses Button.
- User route task: inspect `domains/user` and relevant `apps/admin` route registration.

### Counterexamples

- Scanning all `domains/*` before changing `domains/user`.
- Reading every shared utility before adding a domain-local helper.
- Searching the whole repository before checking the current domain.

### Possible Exceptions

- Architecture audits may scan the full repository.
- Dependency cycle analysis may require project-wide scanning.
- Large migrations may expand scope according to an explicit plan.

### Review Checklist

- Did AI start from the current domain?
- Did AI avoid unrelated domains?
- Did AI explain any scope expansion?
- Was token usage controlled by architecture rather than brute-force scanning?

## Rule AIDA-0804 — Cross-Domain access must use Public API only

**Classification:** MUST

### Rationale

Deep imports across domains destroy encapsulation and force AI to understand internal implementation details of multiple domains.

### Scope

Applies to imports, service calls, events, types, components, hooks, and stores across `domains/*`.

### How to apply

A domain may expose public capabilities through `domains/<domain>/index.ts`. Other domains may import only from that public entry point or a documented public subpath.

### Examples

- `import { getUserDisplayName } from '@/domains/user'`
- `import type { UserSummary } from '@/domains/user'`

### Counterexamples

- `import { normalizeUser } from '@/domains/user/utils/internal'`
- `import { UserTable } from '@/domains/user/components/user-table'` from another domain without public export.

### Possible Exceptions

- Shared, stable contracts may be moved to `shared/contracts` if multiple domains need them.
- Migration may temporarily allow deep imports with an exception record and deadline.

### Review Checklist

- Are cross-domain imports using public entry points?
- Are internal folders private by default?
- Is any deep import documented as a temporary exception?

## Rule AIDA-0805 — Shared is for domain-neutral capabilities only

**Classification:** MUST

### Rationale

`shared/` easily becomes the new `utils/` dumping ground unless it has strict admission rules.

### Scope

Applies to `shared/ui`, `shared/hooks`, `shared/utils`, `shared/network`, `shared/storage`, `shared/config`, `shared/theme`, and any shared package.

### How to apply

Move code to `shared/` only when it is used by multiple domains or is clearly domain-neutral infrastructure. Business-specific logic must stay in its owning domain.

### Examples

- `shared/ui/button`
- `shared/network/http-client`
- `shared/theme/tokens`
- `shared/utils/format-date` only if formatting is domain-neutral

### Counterexamples

- `shared/utils/calculateWalletBalance`
- `shared/components/UserTable`
- `shared/hooks/useOrderRefund`

### Possible Exceptions

- A capability may be promoted from domain to shared after at least two real consumers exist and semantics are generalized.
- Shared experimental code must be marked and reviewed.

### Review Checklist

- Is the code truly domain-neutral?
- Are there multiple real consumers or a clear infrastructure reason?
- Was business meaning removed before promotion to shared?

## Rule AIDA-0806 — Use predictable `index` entry files

**Classification:** SHOULD

### Rationale

Predictable entry files reduce AI search ambiguity and make imports stable.

### Scope

Applies to domains, pages, components, hooks, APIs, types, constants, utils, stores, configs, and shared modules.

### How to apply

Prefer `index.ts`, `index.tsx`, and `index.module.scss` as entry files inside standardized directories. Use named folders for components and capabilities.

### Examples

- `domains/user/components/user-table/index.tsx`
- `domains/user/api/index.ts`
- `domains/user/types/index.ts`
- `shared/ui/button/index.tsx`

### Counterexamples

- `UserTableComponentFinal.tsx`
- `userApiNew.ts`
- `types2.ts`

### Possible Exceptions

- Framework-required filenames may be used at app routing boundaries.
- Large modules may split internal files while preserving a stable public `index`.

### Review Checklist

- Can AI predict the file location before searching?
- Are public imports stable?
- Are filenames consistent within the project?

## Rule AIDA-0807 — Apps are entry shells, not business owners

**Classification:** MUST

### Rationale

Apps should compose domains and shared infrastructure. If apps own business logic, the same business behavior may be duplicated across admin, web, and mobile.

### Scope

Applies to `apps/admin`, `apps/web`, `apps/mobile`, routing, layout, app providers, bootstrapping, and app-specific configuration.

### How to apply

Keep app-level code limited to bootstrapping, routing, layout composition, providers, and environment-specific wiring. Business implementation belongs in domains.

### Examples

- `apps/admin/routes/wallet.tsx` renders `domains/wallet/page`.
- `apps/web/main.tsx` configures app providers.

### Counterexamples

- `apps/admin/pages/wallet` containing wallet business API and state.
- Duplicating user permission logic in each app.

### Possible Exceptions

- App-specific presentation wrappers may live in apps if they do not implement domain rules.
- Micro-frontends may have separate app boundaries but still use domain-first internal structure.

### Review Checklist

- Is business logic inside a domain rather than an app?
- Does app code only compose and route?
- Would adding another app duplicate this logic?
