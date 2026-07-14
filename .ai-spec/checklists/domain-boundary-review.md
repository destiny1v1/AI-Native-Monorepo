# Domain Boundary Review Checklist

Use this checklist for every AIDA domain change.

## Domain Placement

- [ ] Business-specific code is inside `domains/<domain>/`.
- [ ] The change does not add root-level technical buckets such as `api`, `hooks`, `types`, `utils`, or `components`.
- [ ] Domain-only utilities remain inside the domain.
- [ ] Shared code is truly domain-neutral.

## AI Context Control

- [ ] AI started from the current domain.
- [ ] AI did not scan unrelated domains by default.
- [ ] Any scope expansion is explicitly justified.
- [ ] Relevant shared modules were inspected only when needed.

## Public API Boundary

- [ ] Cross-domain imports use `domains/<domain>/index.ts` or documented public subpaths.
- [ ] No other domain imports internal `components`, `hooks`, `api`, `utils`, `store`, or `types` directly.
- [ ] New public exports are documented.

## Deletion / Ownership

- [ ] The domain remains deletable as one directory.
- [ ] Ownership is documented in `DOMAIN.md` or the knowledge graph.
- [ ] Routes and app integration are separated from domain implementation.
