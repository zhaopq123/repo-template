# -*- coding: utf-8 -*-
"""模板仓库自检：文档链接可达、CI 模板同步、必备文件齐全。"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TemplateTests(unittest.TestCase):
    def test_required_files_exist(self):
        for rel in ("README.md", "LICENSE", ".gitignore", ".gitattributes", ".editorconfig",
                    "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "CHANGELOG.md",
                    ".github/workflows/ci.yml", "docs/ci/github-actions.yml"):
            self.assertTrue((ROOT / rel).is_file(), f"missing {rel}")

    def test_ci_template_matches_workflow(self):
        workflow = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        template = (ROOT / "docs/ci/github-actions.yml").read_text(encoding="utf-8")
        self.assertEqual(template, workflow, "docs/ci/github-actions.yml 与实际工作流漂移")

    def test_relative_markdown_links_resolve(self):
        pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        for md in ROOT.rglob("*.md"):
            if ".git" in md.parts:
                continue
            for target in pattern.findall(md.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                path = (md.parent / target.split("#")[0]).resolve()
                self.assertTrue(path.exists(), f"{md.relative_to(ROOT)} -> {target} 不存在")

    def test_license_is_mit(self):
        self.assertIn("MIT License", (ROOT / "LICENSE").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
