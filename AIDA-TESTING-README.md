# AIDA Fullstack + Testing Isolation

这是 AIDA 的测试隔离版本。

## 新增核心原则

```text
Minimum Context Principle
AI 永远只读取完成当前任务所需的最小上下文。
```

## 测试治理

默认不让 AI 读取：

```text
tests/**
*_test.go
*.test.tsx
*.spec.ts
*.stories.tsx
mocks
fixtures
snapshots
```

只有这些情况才读取测试：

1. 用户明确要求写测试或改测试。
2. 测试失败，需要调试。
3. 测试是唯一行为契约。
4. 验证需要读取匹配测试。

## 推荐测试结构

```text
tests/
  unit/
  integration/
  e2e/
  mocks/
  fixtures/
  stories/
  snapshots/
```

## Go 特例

Go 可以保留小型 colocated unit tests：

```text
service.go
service_test.go
```

但 AI 默认仍然不读 `service_test.go`。
