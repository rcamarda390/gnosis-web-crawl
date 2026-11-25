---
title: "Code Analysis 产品讨论与设计方案: 0.3 第二优先：维护负担标黄（warning） (cont. 1)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis 产品讨论与设计方案: 0.3 第二优先：维护负担标黄（warning） (cont. 1)."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-3.md
---

# Code Analysis 产品讨论与设计方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis 产品讨论与设计方案: 0.3 第二优先：维护负担标黄（warning） (cont. 1).

## 0.3 第二优先：维护负担标黄（warning） (cont. 1)

🟢 coupling/internal-leak 已实现并合入 labs/code-analysis（#1206，34c99b6f）。它目前在没有声明入口约定时报 info，只有项目在配置中声明入口文件后才报 warning，以免把常见的深层导入写法当成缺陷；是否按本节统一为 warning，需要在第一批真实项目验收后决定。

## 0.4 审查后忽略

🟢 现有基线（--baseline，见第 11 节）已支持按稳定 ID 接受问题、记录原因和证据哈希：check --update-baseline --reason 写入；证据变化的已接受项重新计入 CI 失败；不再出现的基线条目列为过期；已接受项在 Classic 与 Atlas 中仍列出但不再给图着色。0.3 的“允许审查后忽略”在此基础上补齐：

- 页面上直接提供“忽略并说明原因”，不必手工编辑基线文件；原因为必填。（现状：只能通过命令行写入，--reason 可省略并使用默认文字。）
- 忽略只对 warning 开放。error 可以写入基线以免阻塞 CI，但页面保持红色并标注“已接受的严重问题”。
- 已忽略项默认收起，可随时查看与撤销。（现状：已接受项以淡色和“accepted”标签列出，不收起，页面上不能撤销。）
- 🟢 证据变化后显示“已接受 · 证据已变化”（界面文案为 “accepted · evidence changed”），需要复核。

## 0.5 调整后的顺序

1. 循环依赖改为红色（0.2）：只改规则级别、版本、文案和测试，不需要新的提取能力。
2. 审查后忽略（0.4）：页面操作，复用基线，是 AI 审查结果导入的前提。
3. 代码冗余与集中度（0.3）：重复检测需要新的 token 级比对；集中度用现有模块图和函数度量即可计算。
4. 目录分类与可读性规则，以及 AI 审查结果导入（0.3）：启发式规则先在两到三个真实项目上标定误报，再决定默认是否开启。

验收：在 Archify、AI Voice 和一个外部项目（例如 LangChain libs/core）上，红色项均为循环依赖且证据可核对；黄色项每类抽查十条，记录误报与被忽略的比例；忽略理由在证据变化后会重新提示。

## 0.6 待决定事项

- 仅由延迟或条件导入构成的循环，是否也应标红。
- 模块循环与其中包含的文件循环同为红色时，总览如何合并展示，避免同一结构占满优先项（沿用第 13 节的相关项合并口径）。
- 集中度与文件大小的默认阈值。
- coupling/internal-leak 是否统一为 warning。
- AI 审查结果的导入方式：SARIF、GitHub review comments，或由用户粘贴导出文件。

## 0.7 三类视图与各自的读者

同一次分析结果（findings.json、raw-facts.json、module-graph.json）有三种展示方式，面向不同的读者。三者的文件、函数、依赖和 finding 数量一致，只是详略不同。以下截图均为 Archify 自身（labs/code-analysis 34c99b6f，archify/ 包，TypeScript/JavaScript），深色主题。

1. 🟢 Code Analysis 模块图（Classic）

在架构图上点击 Code Analysis 按钮后出现。每个组件按问题级别描边；点击组件进入它的 finding 列表，点击 finding 或证据路径直接打开对应源码行（例如 shared/atomic-output.mjs 第 320 行）。

> 注释：真的工作需要，或者深挖代码的人，他们需要溯源去检查源码。

Code Analysis 模块图：选中 Shared rendering 组件的 Complex functions finding，左侧打开 shared/atomic-output.mjs 第 316–324 行源码

2. 🟢 Atlas

在阅读栏点击 Atlas 打开。整个仓库画成一圈：外圈弧是模块，刺是文件，点是函数，黄色是 warning；圈内的线是文件依赖。右栏给出总数、finding 分组、复杂度分布和按耦合排序的模块。

> 注释：任何人可看的总结图表。

Atlas：138 个文件、387 条文件依赖、2,841 个函数，右栏列出 318 条 finding 与模块耦合排序

3. 🟢 Atlas 3D（实验原型，未接入产品界面）

实验原型，位于 experiments/atlas-3d/（#1207），数据由同一次运行生成。把 Atlas 画成一棵树：被依赖最多的模块为树干，其他模块按依赖层高度生长在通向树干的最强依赖上，文件是花团，函数是其中的点。

> 注释：有待定位。

Atlas 3D：以 shared 为树干，按依赖层分为 Layer 0–3，右栏核对文件、函数、依赖与 finding 均与 Atlas 一致

## 1. 目标

同时服务两类用户：

- 不需要代码细节的用户，可以直接理解项目的主要结构问题和维护重点。
- 需要细节的用户，可以逐层查看依赖关系、判断依据和具体源码。

后续让 AI 针对不合理或冗余的部分提出重构计划、生成可审阅的修改，并通过验证确认结果。

## 2. 当前实现

当前分析流程为：

```text
源码提取 → 模块依赖图 → 规则判断 → 架构图分析层
```

主要入口和职责：

- archify/modules/code-analysis/lib/analysis.mjs：协调分析流程、校验中间数据、写出结果。
- archify/modules/code-analysis/extract/：Python AST 和 TypeScript Compiler API 提取文件、导入和可用符号信息；每次选择一种语言。
- archify/modules/code-analysis/graphs/module.mjs：按配置、包边界或目录深度聚合模块和依赖。
- archify/modules/code-analysis/evaluate/index.mjs：运行规则并汇总 findings。
- archify/modules/code-analysis/overlay/inject.mjs：把分析结果映射到架构组件，展示指标、依赖图、问题和源码。

### 已有能力

- 文件导入循环：coupling/import-cycle。
- 模块依赖循环：coupling/cycle。
- 高耦合枢纽模块：coupling/hub。
- 文件行数、导入数量、模块 fan-in / fan-out 和 instability 指标。
- 组件状态标记、依赖小图、文件与行号证据、源码上下文。
- 源码快照标识，以及相对 Git 基线的源码变更标记。
- 各阶段 JSON 输出与 schema 校验。

### 当前边界

- 分析在用户点击 Code Analysis 后启动，成功后在服务器生命周期内缓存；源码或配置变化需要重启后重新分析。
- 每次分析只选择一种语言。自动检测命中多种语言时直接报 extract/adapter-ambiguous 失败（extract/index.mjs:22），而 serve 默认不指定语言；只有显式传入 --language 时，其他语言的文件才会被跳过，且跳过数量目前没有统计。
- finding 的 id 原为排序后的流水号（如 COUP-0001），任何 finding 增减都会改变后续 ID；已改为稳定 ID（见第 3 节）。
- overlay payload 只按组件挂载 findings，没有顶层 findings 列表；完全落在未映射模块中的 finding 在界面中没有入口。
- 分析在 serve 的 Promise 中同步执行，期间阻塞事件循环；输出总是写入同一个 analysis/ 目录。
- --config 与默认配置是浅合并，用户只要配置 rules 就会整体覆盖默认规则配置。
- 提取层只记录文件级信息（loc、imports、顶层 symbols），没有函数起止行、分支或嵌套结构。Python 提取器中的 visit_If / visit_Try 等仅用于判断导入是否 lazy / conditional，不计算复杂度。
- 尚无复杂度、重复代码、架构边界约束、完整变更影响分析和自动重构能力。
- 已有源码变更标记不等于完整的变更影响分析。
- 导入循环反映静态结构与潜在初始化风险，不证明运行时必然失败。
- 没有发现问题不等于代码安全或质量良好。
- instability 衡量依赖方向，不应直接当成质量分。
- 规则的 confidence 不能直接解释为“应该重构”的概率。
