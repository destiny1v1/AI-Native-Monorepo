# AI Context Isolation Checklist

## Scope Start

- [ ] Current domain is identified.
- [ ] Current task type is identified: frontend | backend | fullstack | shared | app shell.
- [ ] Initial files are limited to current domain and relevant specification files.

## Scope Expansion

- [ ] Every additional domain read has a documented reason.
- [ ] Every shared module read is directly relevant.
- [ ] App route/bootstrap files are read only when routing or wiring is affected.
- [ ] Full-repo search is avoided unless justified.

## Boundary Safety

- [ ] Cross-domain access uses public contracts.
- [ ] No internal implementation from another domain is imported.
- [ ] If a contract is missing, it is added to the owning domain rather than bypassed.
