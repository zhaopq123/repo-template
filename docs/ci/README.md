# CI 工作流

工作流模板见 [`github-actions.yml`](github-actions.yml)（与 `.github/workflows/ci.yml` 保持同一份内容）。

## 启用方式

仓库里已经自带 `.github/workflows/ci.yml`，克隆/套用模板后无需再配置；如果新仓库没有该文件：

1. 复制 `docs/ci/github-actions.yml` 到 `.github/workflows/ci.yml`
2. 提交推送后 GitHub Actions 自动运行

> 说明：`.github/workflows/` 下的文件在 GitHub 上受 `workflow` 权限保护，
> 通过 API 修改时令牌需要 `workflow` scope；网页端新建/编辑不受此限制。

## 模板包含的检查

- 必备文件存在（README.md / LICENSE / .gitignore）
- 密钥泄漏扫描（常见 token / 私钥头）
- 目录结构打印，便于确认仓库布局
