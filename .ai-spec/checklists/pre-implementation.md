# Pre-Implementation Checklist

Complete before creating or modifying non-trivial code.

## Project Awareness

- [ ] I identified the relevant domain and module owner.
- [ ] I read the relevant module records or documentation.
- [ ] I inspected nearby tests and conventions.
- [ ] I consulted the project knowledge graph.
- [ ] I searched for existing business logic, utilities, APIs, and components.
- [ ] I can explain why new code is necessary or why existing code should be reused.

## Architecture Fit

- [ ] The change belongs in an existing capability folder or a justified new folder.
- [ ] No generic `utils`, `common`, `helper`, or `misc` folder is being introduced.
- [ ] The dependency direction is clear.
- [ ] No circular dependency will be introduced.
- [ ] Architecture-significant decisions have an ADR plan.

## Risk and Verification

- [ ] Security, performance, reliability, and migration risks were considered.
- [ ] Required tests and checks are identified.
- [ ] Documentation and knowledge graph updates are identified.
- [ ] Any expected exception has an owner and expiration date.
