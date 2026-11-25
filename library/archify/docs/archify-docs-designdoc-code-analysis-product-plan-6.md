---
title: "Code Analysis 产品讨论与设计方案: 调整后的交付顺序"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis 产品讨论与设计方案: 调整后的交付顺序."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-5.md
---

# Code Analysis 产品讨论与设计方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis 产品讨论与设计方案: 调整后的交付顺序.

## 调整后的交付顺序

A：先把现有发现交给 AI。 改善问题页证据顺序与文件定位，交付单项任务复制/导出。任务包含 finding ID、规则、文件与行区间、事实和源码证据、证据哈希、源码快照、建议方向、允许修改范围、需要保持的行为、验证要求。区分检测事实和 AI 待确认假设。无法推断业务约束或测试命令时明确待补充，不虚构。先由当前编码 Agent 读取任务、检查工作树并生成 diff，无需先建设新的 Agent 服务或任务状态平台。

验收：从一个复杂函数或边界问题进入，导出任务可定位当前源码；证据变化必须重新确认；AI 能提出有范围限制的修改及验证步骤。

B：补齐“冗余”和“规范”两个入口。 重复检测先做有最小长度门槛的 token 级完全重复，忽略格式与注释，默认排除生成代码和第三方代码；展示全部位置、片段、可核对的重复行数。先保留标识符和字面量，结构相似检测随后再做。相似逻辑仅作候选，由 AI 判断业务语义与是否值得合并。

规范诊断优先导入项目已有 ESLint、Ruff、TypeScript 等检查的结构化结果，保留原规则编号、严重级别、位置和来源，统一证据与任务导出。先定义结果导入协议；执行项目命令须独立设计调用边界。未配置的规范显示未检查，不擅自定义“好代码”。同时支持具体规则的有原因忽略。未使用代码先依赖成熟工具给出候选，暂不自动删除。

验收：在真实仓库中抽查重复与规范诊断的命中依据、误报及排除项；同一问题跨位置合并，不能用告警总量充当优化价值。

C：让修改结果可信。 完善任务范围和证据失效校验，支持审阅 diff、项目测试/lint/typecheck 回执、修改后重新分析。先用文件级反向依赖给出“可能影响”与测试线索，保留完整项目验证要求。

当前 lib/review.mjs 仅按 ID 缺失把旧 finding 归入 fixed，不比较扫描语言、排除项、配置或解析覆盖。关闭规则、改变模块分组或扫描范围也可能导致问题消失。因此 UI 应先表达“不再检测到”，对比记录加入分析配置、规则/分析器版本及覆盖信息；覆盖或口径不一致时标为不可直接比较。函数改名导致 ID 变化也不能直接认定旧问题修复。通过同等覆盖的重分析与行为验证，才可报告完成优化。

## 基础修正与暂缓项

- 修正计划和 README 的过时说明：README 仍要求源码变化后重启，并把 serve 描述为唯一入口；应对齐现有 re-analysis 与 check。
- 核实配置合并：lib/analysis.mjs:loadConfig 当前仍为浅合并。新增嵌套规则配置前定义对象深合并、数组替换、关闭规则的语义，再补回归，不能把它当作已完成项。
- 混合语言仓库仍需显式选择语言。短期提供可操作的语言选择与未分析范围；后续再合并多语言报告，不先承诺跨语言调用分析。
- 暂缓综合质量分、完整任务管理平台、更复杂的架构约束推断与全自动批量重构。优先验证“一个具体问题 → AI 修改 → 验证”的价值。

## 本次验证范围

仅复核当前工作树及 HEAD，未刷新远端 dev，因此不构成针对最新 dev 的合并就绪结论。未修改运行时代码或 UI。模块测试 136 项：134 通过、2 跳过、0 失败；四项 Code Analysis Chrome 浏览器回归全部通过，覆盖统一阅读流程、边界、Python 复杂度、基线与重新分析。浏览器自动化结果不等于新一轮视觉或用户可用性验收；本次视觉判断参考上述已有截图并核对当前生成代码。未重复全仓测试。
