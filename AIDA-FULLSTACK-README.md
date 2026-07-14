# AIDA Fullstack + AI-SES Drop-in Kit

这是可直接丢进项目根目录的 AI First Fullstack Architecture 规范包。

## 核心原则

第一原则不是 MVC、Clean Architecture 或 DDD，而是：

```text
Context Isolation（上下文隔离）
```

AI 做一个业务任务时，默认只读当前 Domain、相关 Shared、相关 App 入口，不默认扫描整个项目。

## 推荐整体结构

```text
your-project/
  apps/
    admin/
    web/
    api/
  domains/
    wallet/
    user/
    order/
    activity/
    risk/
    statistics/
  shared/
    frontend/
    backend/
  .ai-spec/
  AGENTS.md
  CLAUDE.md
```

## Go 后端推荐结构

```text
cmd/
  api/
    main.go
internal/
  domains/
    wallet/
      api/balance/handler.go
      service/balance/service.go
      repository/balance/repository.go
      entity/wallet/entity.go
      dto/balance/dto.go
      cache/balance/cache.go
      public.go
  shared/
    database/
    logger/
```

## 关键决定

- 前端 TypeScript 可以使用 `index.ts` / `index.tsx`。
- Go 后端不强制 `index.go`。
- Go 采用语义文件名：`handler.go`、`service.go`、`repository.go`、`entity.go`、`dto.go`、`cache.go`。
- 统一的是架构思想，不是机械统一文件名。
