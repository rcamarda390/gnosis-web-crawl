---
title: "Code Analysis 产品讨论与设计方案: 3. 三个产品设计方案"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis 产品讨论与设计方案: 3. 三个产品设计方案."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-2.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-4.md
---

# Code Analysis 产品讨论与设计方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis 产品讨论与设计方案: 3. 三个产品设计方案.

## 3. 三个产品设计方案

### 方案一：结论优先，逐层展开

点击分析后，默认展示项目总览：总体结论、最多三项优先关注点、分析覆盖范围。用户点击问题后依次展开原因、模块关系、证据和源码。

```text
项目总览 → 问题摘要 → 关系与原因 → 代码证据 → 完整源码
```

简要用户看第一屏即可掌握重点；详细用户继续使用现有架构图和源码面板。后续在问题旁加入“生成重构建议”。

成本：低到中。 主要新增结果聚合和总览展示，复用现有提取、规则与证据。

实现时必须按唯一 finding 去重，避免同一循环关联多个组件后被重复计数；未映射到架构图的模块也应纳入项目结论。

### 方案二：快速报告与架构探索双视图

提供两个结果入口，共享同一次分析数据：

- 快速报告：按主题回答项目结构、主要风险、优化方向。
- 架构探索：从组件进入指标、依赖关系和源码。

报告中的问题可以跳转到对应图形和证据；用户可以勾选多个主题，后续生成组合重构计划。

成本：中。 需要维护两套信息组织与导航，但结论生成逻辑和底层数据应共享。

适合两类用户需求差异较大的产品。需要避免两个视图重复维护文案或出现不一致结论。

### 方案三：以重构任务为核心的工作台

把分析结果组织为可处理的候选任务，每项包含：观察到的事实、可能影响、建议改法、涉及文件和验证方式。

可逐步支持“待确认、已接受、已忽略、已生成修改、已验证”等状态。简要用户看任务摘要，详细用户检查证据和调整范围。

成本：高。 需要任务存储、状态管理、快照失效检查以及修改与验证闭环。

该方案最贴近 AI 重构目标，但必须区分检测事实与设计建议。例如高耦合可以被检测到，是否需要拆分仍取决于业务职责和使用方式。

### 推荐选择

先采用方案一，并为方案三保留数据接口。尽快完成“看结论、查证据”的体验，再逐步把已确认的问题转成重构任务。

“保留数据接口”在第一阶段具体指：

- 每个 finding 具有稳定 ID，由规则 code 与排序后的涉及对象计算：文件级问题用文件路径，模块级问题用模块的分组路径（目录、分组名或根文件），不依赖行号、输出顺序或生成的 module id（module id 会因重名加后缀）。修改 modules.depth / groups 会改变模块本身，模块级 ID 随之变化。已实现：格式为 COUP- 加 12 位十六进制哈希，见 evaluate/index.mjs 的 assignIds。
- 每个 finding 带 evidenceDigest：只对涉及文件的源码做哈希。现有 snapshotId 覆盖整个仓库的源码，任意无关修改都会让全部证据失效，粒度过粗。已实现：有 raw facts 时附带 evidenceDigest: { files, sha256 }，模块级问题覆盖其模块内全部文件。

需要预先约定“同一问题”的口径：例如循环中新增一个文件、或同一组文件从 eager 变为 deferred 时，按新问题处理还是按状态变化处理。

改动范围不只在 findings schema：overlay 用 id 关联指标与去重，现有测试断言了 COUP-0001 格式，均需同步调整。稳定 ID 是后续所有阶段（加入新规则、前后对比、任务状态）的硬前置。

## 4. 建议扩展的四类能力

### 4.1 复杂度与职责集中

优先检测函数圈复杂度、嵌套深度和函数长度。总览指出复杂逻辑集中的位置，细节定位到函数与分支。

函数长度作为辅助信号，不单独断定必须重构；文件承担多个职责需要进一步结合结构和业务语义确认。

价值：从模块依赖深入到函数内部，形成范围较明确的重构候选。

### 4.2 重复代码

逐步识别完全重复和结构相似的代码块，展示重复位置、共同片段和差异。AI 后续判断是否适合提取公共逻辑。

相似代码不一定具有相同业务语义，不应自动合并。

价值：识别冗余和重复维护成本。

### 4.3 架构边界检查

加入明确配置的依赖约束，例如领域层不能依赖 UI、外部模块不能引用某模块的内部实现。模块用路径 glob 选择（module id 会随分组配置变化）；违规判定基于 facts.imports 的完整文件级导入，而不是模块边（模块边上的 evidence 最多保留 5 条）。“不能引用内部实现”需要先定义公开入口（配置 public glob，或约定 index.* / __init__.py）。findings schema 的 dimension 枚举需要增加对应取值。

架构图组件类型表示部署类型而非分层，且 evaluate 在读取架构 IR 之前运行，因此用架构图作为约束来源需要额外把 IR 与映射传入 evaluate，建议放在路径 glob 版本之后。

架构图表达的设计意图可以成为约束来源，但不能仅凭图上缺少连线就认定代码违规。

价值：连接设计意图和实际代码，是与 Archify 定位紧密相关的能力。

已实现（路径 glob 分层规则）：规则 architecture/boundary，在 --config 的 boundaries 中声明 layers（名称 → 路径 glob）与 rules（from 加 disallow 或 allow）。按需启用：未配置时不运行，总览显示“未检查”而非“通过”。基于 facts.imports 判定，每对 from → to 层合并为一条 warning，列出全部越界导入；类型导入计入并标注。配置错误以 config/boundaries-invalid 停止分析。覆盖信息列出各层匹配的文件数。用法见 archify/modules/code-analysis/docs/USAGE.md。尚未实现：“不能引用内部实现”（需公开入口定义）以及以架构图作为约束来源。

### 4.4 变更影响范围

针对用户选择的文件或本次修改，展示直接依赖者、间接可能受影响模块，以及可识别的关联测试。

基础版本应基于 raw-facts 中的文件级导入做反向遍历：模块图没有文件级边，且排除了测试文件，而 raw-facts 保留了测试文件的导入，可以直接找出传递依赖已改文件的测试。现有源码变更标记只对 overlay 需要的文件计算、不报告删除的文件、基线固定为提取时的 HEAD，用作影响分析的起点需要扩展到全部文件并支持选择基线。pytest fixture / conftest 注入、动态导入和未解析导入会造成漏报。静态可达关系应标为“可能影响”，不能等同于实际运行影响。

价值：帮助判断修改范围，为 AI 重构选择验证范围。

### 后续候选：未使用代码与导出

可以后续加入，但动态导入、反射、框架注册与外部调用容易造成误判。初期应展示待确认候选，不能直接自动删除。

## 5. 推荐的三个实施阶段

讨论最初考虑第一阶段包含复杂度、重复代码和总览。进一步聚焦后，推荐以下顺序，以保证每批都有独立用户价值。
