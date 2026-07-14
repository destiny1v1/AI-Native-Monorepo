# AI-SES Drop-in Project Kit

这个目录就是“可以直接丢进项目根目录”的版本。

## 怎么用

把本目录里面的所有文件和文件夹复制到你的项目根目录：

```text
your-project/
  .ai-spec/
  AGENTS.md
  CLAUDE.md
  .cursor/rules/ai-ses.mdc
  .windsurfrules
  .trae/AI_SES_PROJECT_RULES.md
  AI-SES-README.md
  AI_EDITOR_MAPPING.md
```

## 谁读哪个文件

| 工具 | 自动/主要读取 | 文件位置 |
|---|---|---|
| Codex | `AGENTS.md` | 项目根目录 |
| ZCode | `AGENTS.md` | Workspace / 项目根目录 |
| Claude Code | `CLAUDE.md` | 项目根目录 |
| Cursor | `.cursor/rules/*.mdc` | `.cursor/rules/ai-ses.mdc` |
| TRAE | Project Rules / User Rules | 复制 `.trae/AI_SES_PROJECT_RULES.md` 内容到 TRAE Rules |
| Windsurf | `.windsurfrules` | 项目根目录 |

## 核心原则

`.ai-spec/` 是完整规范正文。

`AGENTS.md`、`CLAUDE.md`、`.cursor/rules/ai-ses.mdc`、`.windsurfrules`、TRAE Rules 都只是入口文件。

不要把整套规范塞进单个 prompt；让 AI 通过入口文件按需读取 `.ai-spec/`。
