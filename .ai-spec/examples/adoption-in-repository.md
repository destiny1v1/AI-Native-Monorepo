# Example Repository Adoption

Recommended placement:

```text
repo/
  .ai-spec/
    README.md
    SPEC-MANIFEST.yaml
    chapters/
    checklists/
    templates/
  docs/
    adr/
    modules/
  src/
    auth/
      MODULE.md
      index.ts
```

Recommended AI instruction:

```text
Before implementing, read .ai-spec/SPEC-MANIFEST.yaml,
.ai-spec/chapters/00-core-standard.md,
.ai-spec/chapters/01-project-awareness.md,
.ai-spec/chapters/04-knowledge-graph.md, and
.ai-spec/checklists/pre-implementation.md.

Follow AI-SES rules and update durable context artifacts when required.
```

This is an adapter instruction, not the specification itself. The specification remains the modular system.
