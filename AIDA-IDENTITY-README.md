# AIDA Identity + Zero Onboarding

这一版解决的是：

```text
新 AI 拿到仓库后，不需要问人，也能知道：
  环境在哪里
  服务是什么
  日志怎么看
  权限是什么
  凭据如何装配
```

但真实长期生产密钥不裸提交进 Git。

仓库提交：

```text
.platform/identity/manifest.yaml
.platform/identity/**/policy.yaml
.platform/identity/**/*.keyref
.platform/identity/bootstrap/*
```

本地自动装配：

```text
.platform/local/identity/**
```

`.platform/local/` 默认 gitignore。

## Bootstrap

```powershell
.platform/identity/bootstrap/bootstrap.identity.ps1 -Environment production -Role readonly -DryRun
```

## 原则

```text
Zero Onboarding:
任何新 AI 克隆仓库后，应能从 .platform 获得完整工程上下文。

No Raw Long-lived Production Secrets in Git:
Git 存引用、策略、装配机制，不裸存长期生产密钥。
```
