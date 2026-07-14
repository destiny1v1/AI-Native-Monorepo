# 主流 AI 编辑器接入对应表

| AI 工具 | 读取入口 | 本包已提供文件 | 使用方式 |
|---|---|---|---|
| Codex | `AGENTS.md` | `AGENTS.md` | 直接放项目根目录 |
| ZCode | `AGENTS.md` | `AGENTS.md` | 直接放 Workspace / 项目根目录 |
| Claude Code | `CLAUDE.md` | `CLAUDE.md` | 直接放项目根目录 |
| Cursor | `.cursor/rules/*.mdc` | `.cursor/rules/ai-ses.mdc` | 直接放项目根目录，保留 `.cursor/rules/` 结构 |
| TRAE | Project Rules / User Rules | `.trae/AI_SES_PROJECT_RULES.md` | 打开 TRAE，把内容粘贴到 Project Rules |
| Windsurf | `.windsurfrules` | `.windsurfrules` | 直接放项目根目录 |

## 最小可用结构

如果只支持 Codex、ZCode、Claude Code：

```text
your-project/
  .ai-spec/
  AGENTS.md
  CLAUDE.md
```

## 完整结构

```text
your-project/
  .ai-spec/
    SPEC-MANIFEST.yaml
    chapters/
    checklists/
    rules/
    templates/
    schemas/

  AGENTS.md
  CLAUDE.md

  .cursor/
    rules/
      ai-ses.mdc

  .trae/
    AI_SES_PROJECT_RULES.md

  .windsurfrules
```


## AIDA 默认扫描范围

AI 在业务开发时不要默认扫描整个项目。

```text
允许默认读取：
  domains/<current-domain>/
  shared/<relevant-shared-module>/
  apps/<relevant-app-route>/
  .ai-spec/核心规则

不允许默认读取：
  domains/* 全部业务域
  shared/* 全部公共库
  全仓库无差别搜索
```

需要扩大范围时，必须先说明原因。


## Backend / Go AIDA

Go 后端不要强制全部 `index.go`。

推荐：

```text
internal/domains/wallet/api/balance/handler.go
internal/domains/wallet/service/balance/service.go
internal/domains/wallet/repository/balance/repository.go
internal/domains/wallet/entity/wallet/entity.go
internal/domains/wallet/dto/balance/dto.go
```

统一的是：

```text
Domain first
模块 = 文件夹
业务动作 = 文件夹
AI 默认只读当前 Domain
```

不是机械统一文件名。
