---
title: "第一批外部真实项目闭环验收: 本地证据索引"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-batch1-external-validation.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use 第一批外部真实项目闭环验收: 本地证据索引."
relates_to:
  - by-subject/archify/docs/archify-docs-validation-code-analysis-batch1-external-validation.md
---

# 第一批外部真实项目闭环验收

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/validation/code-analysis-batch1-external-validation.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use 第一批外部真实项目闭环验收: 本地证据索引.

## 本地证据索引

均位于仓库根目录的 out/batch1-external-validation/：

- source.zip：原始外部提交的 archive；config.before.py / config.after.py：修改前后文件。
- before/ / after/：完整事实、findings、overview 与 review JSON。
- before-receipt.json / after-receipt.json：两轮分析回执。
- task.json / task.md：真实导出任务；task.after.json / verify-after-receipt.json：失效校验结果。
- change.patch：可审阅的实际修改；verify_behavior.py / behavior.json：行为对照及结果。
- project-tests.log / format.log / mypy.log / mypy-before.log：项目局部检查。
- full-project-tests.log / full-project-tests-before.log：候选及原始文件全套结果。
- archify-browser.log：当前分析器工作树的浏览器回归。

这些是本地复核证据，非稳定发布资源，不将外部项目源码复制进 Archify 的 tracked fixtures。
