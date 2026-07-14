# ANES AI Native Monorepo

这是我们讨论后的最终基线：

```text
Control Plane:
  .platform/
  domains/

Data Plane:
  apps/
  shared/
  packages/
```

## 关键变化

`domains/` 不再直接放 React / Go 代码。

`domains/` 只放业务元数据：

```text
manifest.yaml
api.yaml
events.yaml
permissions.yaml
menus.yaml
database.yaml
ownership.yaml
README.md
```

真实代码：

```text
apps/admin/src/domains/wallet
apps/api/internal/domains/wallet
```

这样部署、Docker、CI/CD 仍然按 apps 走，AI 上下文仍然按 Domain 走。
