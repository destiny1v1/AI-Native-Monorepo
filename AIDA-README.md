# AIDA + AI-SES Drop-in Kit

这是可以直接丢进项目根目录的 **AI First Architecture** 规范包。

## 核心结论

项目按三层组织：

```text
apps/       # 应用入口、路由、布局、Provider，不拥有业务逻辑
domains/    # 所有业务领域，每个领域自包含
shared/     # 真正通用、领域无关的公共能力
```

## AI 读取边界

任何 AI 做业务开发时，默认只允许先读取：

```text
domains/<当前业务域>/
shared/<相关公共能力>/        # 只有需要时读取
apps/<相关应用路由>/           # 只有涉及路由/入口时读取
.ai-spec/核心规则
```

默认不允许全项目扫描。跨 Domain 调用必须通过 `domains/<domain>/index.ts` 公共接口。

## 谁读哪个入口

```text
Codex       -> AGENTS.md
ZCode       -> AGENTS.md
Claude Code -> CLAUDE.md
Cursor      -> .cursor/rules/ai-ses.mdc
TRAE        -> .trae/AI_SES_PROJECT_RULES.md
Windsurf    -> .windsurfrules
```

## 最推荐目录

```text
your-project/
  apps/
    admin/

  domains/
    user/
    wallet/
    order/
    risk/
    statistics/

  shared/
    ui/
    hooks/
    utils/
    network/
    storage/
    config/
    theme/

  .ai-spec/
  AGENTS.md
  CLAUDE.md
  .cursor/rules/ai-ses.mdc
  .trae/AI_SES_PROJECT_RULES.md
  .windsurfrules
```
