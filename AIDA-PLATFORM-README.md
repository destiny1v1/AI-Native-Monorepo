# AIDA Platform + AI-SES

这是 AI Native Engineering 版本。

新增：

- `.platform` 工程中台。
- Domain-aware CI/CD。
- Declarative server profiles。
- AI Operations Permission Model。
- Production read-only diagnostics。
- Git + CI/CD as the only source of change.

## 核心原则

```text
生产环境永远是真相来源 Source of Truth，
但永远不是修改来源 Source of Change。
```

修改只能发生在 Git。

进入生产只能通过 CI/CD。
