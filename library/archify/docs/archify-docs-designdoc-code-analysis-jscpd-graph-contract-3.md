---
title: "jscpd 图复用：原生合同实现与迁移边界: 初轮提出的最小原生合同（历史方案）"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-graph-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use jscpd 图复用：原生合同实现与迁移边界: 初轮提出的最小原生合同（历史方案）."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract-2.md
---

# jscpd 图复用：原生合同实现与迁移边界

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-graph-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use jscpd 图复用：原生合同实现与迁移边界: 初轮提出的最小原生合同（历史方案）.

## 初轮提出的最小原生合同（历史方案）

| 建议任务 | 原生改动位置 | 预期能减少的维护 |
| --- | --- | --- |
| 公开 resolved import iterator | basta/src/graph.rs 的私有目标表与 public getters | 桥接不用再次装配索引和解析已知目标，glob 也能拿到真实展开目标。 |
| 保留 origin、syntaxKind、statement identity/line | model.rs::Import、JS CjsImport 收集点与 collect_imports 投影 | 可靠筛选真实导入，聚合语句，减少外围源码重判和 side-effect 猜测。 |
| 保留 lazy/conditional/type-only 的执行语义 | JS/Python AST visitor 和 Import 输出 | 可以逐步替代当前执行语义提取；默认参数、decorator、TYPE_CHECKING、编译选项需要合同对照。 |
| Python 动态 loader 的 per-call 记录 | Python Expr::Call 与 loader 绑定分析 | 通过别名、局部遮蔽、重绑定和计算式对照后，才可删除对应 loader 识别逻辑。 |

前三项中的 iterator 是小接口改动；执行上下文和动态 loader 需要实际语义实现，不能只增加几个字段就宣称完成。这是初始调查时的方案；本地实现和最新验收见本文开头，尚未发布上游。

直接调用 OXC/Ruff 的公开 AST 也是可行路线，但 basta::Analyzer.analyze 当前只返回 FileFacts，不返回 OXC ModuleRecord。另建 OXC/Ruff collector 仍需维护导入与执行语义适配，而现有 TypeScript/Python 路径已经复用成熟 parser。若目标是减少自研，优先推动现有原生投影保留必要信息。

## 初轮拟议验收与范围（历史方案）

当时建议先处理 resolved iterator 与 import provenance 两个独立任务，再以这些反例和现有提取器合同测试验收 JS/TS 迁移。该路线用于探索图复用，不属于当前 C6 产品整合计划。若将来重新评估，应通过执行语义、配置、未解析原因和来源快照对照后，再决定能删除哪些 collector/resolver 包装；函数指标、模块分组和产品规则另按其职责评估。

现有提取器也有待补项：JS 条件 require 未标 conditional；缺失 Python 子模块时，双方都未保留预期的已知包初始化边。它们保留为后续口径确认与修复项，未用“工具一致”替代语义正确性。

该调查阶段使用固定版本和最小边界输入，不外推到全语言、框架、glob、总体 precision/recall 或性能收益。当时没有新增产品运行代码，也没有重复运行与该调查无关的全仓测试。源码与命令、原始输出、简化实验、核验脚本和哈希由贡献者独立保留；由 Codex（GPT-6 系列，含子代理）执行的检查不代表维护者已接受范围。

上游源码：[Import 与 FileFacts](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/rust/crates/basta/src/model.rs#L205)、[JS 事实投影](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/rust/crates/basta/src/lang/javascript.rs#L2412)、[公开 Analyzer](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/rust/crates/basta/src/lang/mod.rs#L59)。背景见 [复用与性能说明](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-reuse.md)。
