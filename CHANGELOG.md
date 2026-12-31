# 更新日志

所有显著改动记录在此文件。
格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，
版本遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### Added
- 初始模板：README 骨架、MIT 许可证、通用 .gitignore
- CI 工作流、Issue/PR 模板、贡献指南
- `.gitattributes`（统一 LF / 二进制保护 / Windows 脚本 CRLF）与 `.editorconfig`
- `SECURITY.md` 漏洞报告策略
- `tests/test_template.py` 模板自检（必备文件、CI 模板同步、Markdown 相对链接、许可证）

### Fixed
- `docs/ci/github-actions.yml` 与实际 `.github/workflows/ci.yml` 漂移（旧版只有 `ls -la`），已同步为同一份工作流；`docs/ci/README.md` 不再内嵌过期 YAML。
- README 末尾多余空行清理。
