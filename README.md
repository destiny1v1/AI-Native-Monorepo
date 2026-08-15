# AI Native Monorepo

> **ANES · AI Native Engineering Specification**
> 面向 AI 原生开发的全栈单仓库工程基线（Control Plane / Data Plane 架构）
> An AI-native fullstack monorepo baseline built on the ANES (AI Native Engineering Specification).

---

## 项目简介 / What Is This

本仓库是一个 **AI Native Monorepo**：整个工程（工程规范、领域元数据、运行时应用、共享能力）以「AI 优先」方式组织，让 AI 编码助手（Codex / Claude Code / Cursor / Windsurf / TRAE 等）以最小上下文、按领域精准定位代码，同时保持传统工程（构建、Docker、CI/CD、部署）按应用正常运作。

This repository is an AI-native monorepo engineered around one goal: AI agents can understand and modify the system with **minimum context**, while build/deploy/CI still follow **runtime apps** as usual.

- 规范体系：`.ai-spec/`（AI-SES，15 章正文章节 + 模板 + 检查清单）
- 工程中台：`.platform/`（AI 规则、架构、部署、身份、流水线、监控、安全等）
- 业务领域：`domains/`（wallet / user / order，纯元数据）
- 运行时应用：`apps/`（admin / web / api / worker）

---

## 核心理念 / Core Ideas

| 理念 | 说明 |
|---|---|
| **AI First** | 仓库结构、上下文路由、工作流都以 AI 高效理解与安全修改为第一优先级 |
| **Domain First** | 业务按领域（Domain）组织，领域清单是 AI 定位代码的唯一入口 |
| **Platform First** | `.platform/` 是工程操作系统：AI 先读清单，而不是猜测或全量扫描 |
| **Minimum Context** | AI 只读取完成任务所需的最小上下文，禁止默认全仓库扫描 |
| **Everything as Code** | 规范、权限、部署、身份、流水线全部以代码/声明式文件管理 |

English: *AI First · Domain First · Platform First · Minimum Context · Everything as Code*

---

## 架构总览 / Architecture

采用 **Control Plane（控制面）/ Data Plane（数据面）** 分离架构。

```text
Control Plane（工程知识与业务元数据）:
  .platform/   工程操作系统（AI 规则、架构、部署、身份、流水线、监控、安全、工具）
  domains/     业务领域元数据（manifest / api / events / permissions / menus / database / ownership）

Data Plane（可运行的真实代码）:
  apps/        运行时应用（构建、Docker、部署、K8s、CI/CD 按应用进行）
  shared/      全局共享能力（领域无关）
  packages/    可抽取复用的库
```

### 物理分离，逻辑统一 / Physical Separation, Logical Domain

前端与后端代码在 `apps/` 内保持物理分离（尊重 React / Go 各自生态），业务领域通过 `domains/<domain>/manifest.yaml` 逻辑统一：

```yaml
# domains/wallet/manifest.yaml
name: wallet
runtime:
  frontend:
    admin: apps/admin/src/domains/wallet
    web: apps/web/src/domains/wallet
  backend:
    api: apps/api/internal/domains/wallet
    worker: apps/worker/internal/domains/wallet
tests:
  frontend: tests/frontend/wallet
  backend: tests/backend/wallet
```

AI 先读领域清单，再只读清单声明的运行时路径 —— 不扫描无关领域。

---

## 目录结构 / Repository Structure

```text
.
├── .ai-spec/                 # AI-SES 工程宪法：15 章规范 + templates/ + checklists/ + schemas/ + scripts/
├── .platform/                # 工程操作系统（控制面）
│   ├── MANIFEST.yaml         #   ⭐ AI 首读入口：仓库操作系统索引
│   ├── ai/rules/             #   AI 规则：architecture / coding / review / security / operations-permission
│   ├── architecture/         #   架构知识
│   ├── deploy/               #   声明式部署：development / testing / staging / production
│   ├── environments/         #   环境变量模板
│   ├── identity/             #   身份与零上手：manifest / policies / keyrefs / bootstrap
│   ├── local/                #   本地自动装配（默认 gitignore）
│   ├── manifests/            #   服务 / 容器 / 数据库 / MQ / Redis / 域 清单
│   ├── monitoring/           #   监控
│   ├── pipelines/            #   CI/CD 流水线定义与策略
│   ├── playbooks/            #   手册
│   ├── runtime/              #   运行时知识
│   ├── security/             #   安全
│   └── tools/                #   Python 工具：validate / detect / guard
├── apps/                     # 运行时应用（数据面）
│   ├── admin/                #   React + Vite 管理后台
│   ├── web/                  #   React + Vite 前台 / H5
│   ├── api/                  #   Go 后端 API（Go 1.22）
│   └── worker/               #   Go 工作者 / 消费者 / 定时任务（Go 1.22）
├── domains/                  # 业务领域元数据（非运行时代码）
│   ├── wallet/               #   钱包域
│   ├── user/                 #   用户域
│   └── order/                #   订单域
├── shared/                   # 全局共享能力：ui / hooks / utils / network / storage / logger / types / constants / theme
├── packages/                 # 可抽取库：ui / sdk / ts-config / eslint-config / go-common
├── tests/                    # 测试与工件：unit / integration / e2e / frontend / backend / mocks / fixtures / snapshots / stories / performance / security
├── scripts/                  # 项目脚本：clean / database / deploy / docker / generate
├── docs/                     # 产品文档：prd / api / database / meeting / change-log
├── .github/workflows/        # CI：AIDA Platform Check
├── AGENTS.md                 # Codex / ZCode 入口
├── CLAUDE.md                 # Claude Code 入口
├── .cursor/rules/ai-ses.mdc  # Cursor 入口
├── .windsurfrules            # Windsurf 入口
└── .trae/AI_SES_PROJECT_RULES.md  # TRAE 入口
```

---

## 技术栈 / Tech Stack

| 层 | 技术 |
|---|---|
| 前端 | React + TypeScript + Vite + CSS Modules（`apps/admin`、`apps/web`，npm workspaces） |
| 后端 | Go 1.22（`apps/api`、`apps/worker`，`go.work` workspace） |
| 规范/工具 | Python 3（规范校验、平台校验、受影响域检测、架构守卫） |
| 部署 | 每个应用自带 `Dockerfile`；`go.work` 统一 Go 模块；声明式环境目录 |

---

## 业务领域 / Domains

| 领域 | 元数据 | 运行时代码（清单路由） |
|---|---|---|
| `wallet` 钱包 | `domains/wallet/` | `apps/admin/src/domains/wallet`、`apps/api/internal/domains/wallet`、`apps/worker/internal/domains/wallet` |
| `user` 用户 | `domains/user/` | 由 `domains/user/manifest.yaml` 声明 |
| `order` 订单 | `domains/order/` | 由 `domains/order/manifest.yaml` 声明 |

每个领域目录包含：`manifest.yaml`、`api.yaml`、`events.yaml`、`permissions.yaml`、`menus.yaml`、`database.yaml`、`ownership.yaml`、`README.md`。

---

## AI 智能体接入 / AI Agent Onboarding

### 入口文件 / Entry Points

| AI 工具 | 入口文件 |
|---|---|
| Codex / ZCode | `AGENTS.md` |
| Claude Code | `CLAUDE.md` |
| Cursor | `.cursor/rules/ai-ses.mdc` |
| Windsurf | `.windsurfrules` |
| TRAE | `.trae/AI_SES_PROJECT_RULES.md` |

### 首读路径 / First-Read Flow

```text
1. AGENTS.md / CLAUDE.md      # 工具入口
2. .platform/MANIFEST.yaml    # ⭐ 仓库操作系统索引（ANES-1401 MUST）
3. domains/<domain>/manifest.yaml  # 领域清单（ANES-1404 MUST）
4. 清单声明的运行时路径        # 只读相关代码，不扫描无关领域
```

### 默认工作流（来自 MANIFEST.yaml）

```text
read_ai_rules → read_platform_manifest → locate_domain_manifest
→ read_mapped_runtime_paths → modify_domain_only → run_affected_tests → commit → ci_cd
```

### 最小上下文策略 / Minimum Context

- ✅ 默认允许读取：`domains/<当前领域>/`、相关 `shared/`、相关应用路由、`.ai-spec/` 核心规则
- ❌ 默认禁止：全仓库扫描、无关领域、测试文件（除非任务涉及测试或验证失败）
- 跨域调用必须通过领域公共接口（如 `domains/<domain>/index.ts`）

---

## 快速开始 / Getting Started

### 前置要求 / Prerequisites

- Node.js（npm workspaces，前端）
- Go 1.22+（后端）
- Python 3（规范/平台校验工具）

### 安装与校验 / Install & Validate

```bash
npm install                  # 安装前端 workspaces 依赖
npm run validate:spec        # 校验 AI-SES 规范完整性（.ai-spec/scripts/validate_ai_ses.py）
npm run validate:platform    # 校验 .platform 结构（.platform/tools/validate_platform.py）
npm run detect               # 检测受影响领域（.platform/tools/detect_changed_domains.py）
npm run guard                # 架构守卫（.platform/tools/architecture_guard.py）
```

### 本地运行 / Run Locally

```bash
# 前端
npm run dev -w apps/admin    # 管理后台（Vite）
npm run dev -w apps/web      # 前台 / H5（Vite）

# 后端（Go workspace）
go work sync
cd apps/api && go run ./cmd          # API 服务
cd apps/worker && go run ./cmd       # Worker 服务
```

> 说明：当前为初始基线版本，各应用为脚手架状态（如 `apps/api/cmd/main.go` 为空入口、`vite.config.ts` 待配置），领域清单为最小声明，业务代码将按领域清单逐步填充。

---

## CI/CD

`.github/workflows/aida-platform-check.yml`（PR 与 push 到 `main` 时触发）：

1. `validate_ai_ses.py` — 校验 AI-SES 规范
2. `validate_platform.py` — 校验 `.platform` 结构
3. `detect_changed_domains.py` — 检测受影响领域（Domain-aware CI）

部署原则（`.platform/deploy/README.md`）：声明式部署，按环境（development / testing / staging / production）组织，不用 IP 命名服务器目录。

---

## 身份与零上手 / Identity & Zero Onboarding

- `.platform/identity/`：按环境（development / staging / production）× 角色（deploy / readonly）组织 `policy.yaml` + `keyref`
- 密钥装配：`.platform/identity/bootstrap/`（`bootstrap.identity.ps1` / `.sh` / `.py`）自动装配，本地装配放 `.platform/local/`（gitignore）
- 原则：**生产环境是真相来源，但永远不是修改来源**；Git 只存引用与策略，不裸存长期生产密钥

---

## 测试 / Testing

`tests/` 下按类型隔离：`unit / integration / e2e / frontend / backend / mocks / fixtures / snapshots / stories / performance / security`。

AI 默认不读取测试文件，仅在以下情况读取：

1. 用户明确要求写/改测试
2. 测试失败需要调试
3. 测试是唯一行为契约
4. 验证需要匹配测试

---

## 文档导航 / Documentation Map

| 文档 | 内容 |
|---|---|
| `README.md`（本文件） | 仓库总览 |
| `.platform/README.md` | 工程中台说明 |
| `.ai-spec/SPEC-MANIFEST.yaml` | AI-SES 规范清单（15 章、模板、检查清单） |
| `.ai-spec/chapters/14-ai-native-monorepo-architecture.md` | ⭐ Monorepo 架构规则（ANES-1401 ~ 1404） |
| `ANES-MONOREPO-README.md` | ANES 基线决策记录 |
| `AIDA-README.md` 等 `AIDA-*.md` | AIDA（AI First Architecture）规范包说明 |
| `AI_EDITOR_MAPPING.md` | 主流 AI 编辑器接入对照表 |
| `docs/` | 产品文档（prd / api / database / meeting / change-log） |

---

## 当前状态 / Status

- ✅ 工程基线：Control/Data Plane 结构、领域清单、AI 入口、平台规则、CI 校验、身份装配
- 🚧 应用代码：脚手架阶段，等待按领域清单填充业务实现
