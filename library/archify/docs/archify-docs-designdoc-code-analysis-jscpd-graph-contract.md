---
title: "jscpd 图复用：原生合同实现与迁移边界"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-graph-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use jscpd 图复用：原生合同实现与迁移边界."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract-2.md
---

# jscpd 图复用：原生合同实现与迁移边界

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-graph-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use jscpd 图复用：原生合同实现与迁移边界.

## 当前产品接入范围

本轮在完整 [#1301](https://github.com/tt-a1i/archify/pull/1301)（2877c1576610fe171c562f37cc53c5d6bb77e91a）上整合 [C6 重复检测](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd.md)：另行安装 jscpd 5.4.3，默认关闭，覆盖 JS、TS、Python、Java、Go、Rust。五个语言 adapter 的依赖解析、调用、函数事实和语言范围继续保留；jscpd 的六语言 token 检测能力不等于 basta 提供了六语言的同等图/调用契约。

本文的本地 native fork 与图桥接均为独立研究，不作为本轮产品依赖或 collector 替换交付。当前组合的测试、平台与分发包结果应记录在对应 PR/CI 回执中；下列实验计数和性能数据保留其原版本、源码与范围。

## 独立实验记录（2026-11-10）：两个本地原生改动

该轮研究冻结 jscpd master@b82d84186389590fed0813d005391f3b8147dcfa（5.4.3 / basta 0.3.3），Archify 消费者基于 labs/code-analysis@bf0a29e7664f52973d06a8e6a608df2db1ecbd39 的历史 C6 候选。未改版另建基线，旧实验保留；这不是 #1301 六语言 C6 的集成验证。

| 任务 | 本地实现 | 已减少的职责 |
| --- | --- | --- |
| 公开已解析目标边 | Graph::resolved_imports() 借用每条 Import 及原生解析得到的 Option<ModuleId>，保留 None 和 glob 展开目标。 | 新桥接直接取目标，不再重建 ModuleIndex、装配 alias/import roots 或再次调用 resolver/glob resolver。 |
| 保留来源和执行语义 | Import 新增 origin、statement、statement_type_only、lazy、conditional；JS/Python AST 收集时填写，glob 展开时保留。 | 消费者按来源过滤提示边、合并同一次导入的绑定，并读取类型、条件和延迟标记，不再从外围猜测。 |

origin 区分 Declaration、ReExport、Require、DynamicImport、PathHint、ResolveHint、Glob、Component；原有 kind 仍表示绑定形式。basta 的死代码可达性可以继续保守地沿提示边遍历，源码依赖消费者单独过滤 PathHint/ResolveHint，保留真正的 side-effect import。

statement 使用 UTF-8 字节位置，区分同一行不同语句。声明/re-export 按 statement offset 合并绑定，require/dynamic/glob 按 start offset 区分加载事件；同一语句两次调用不会被合并。整句 statement_type_only 与绑定 type_only 分开，支持 verbatimModuleSyntax 的擦除差异。

JS 保留真实 import/re-export、require、require.resolve、dynamic import、glob 和执行上下文。Python 补充标准 importlib.import_module / __import__、别名、遮蔽及重绑定保护；计算式和不能确认的 loader 目标保持 opaque。函数体、默认参数、decorator、类体、TYPE_CHECKING 和分支按各语言语义处理。标记描述静态上下文，不能证明运行时导入安全。

## 消费者验收与简化

在最新未改版和候选上运行相同的 16 组输入，仅替换现有事实中的 imports 和相应 unresolved 占位计数，调用真实 buildGraph / evaluateGraph，并检查 schema/引用不变量。最终候选 133/133 项检查通过，完成 16 次桥接、16 次现有提取及 96 对真实图构建/评估；配对静态核验另有 58/58 项通过。检查数不等于独立样例数。

最新基线重新复现下文五项偏差：普通路径字符串假环、显式扩展名 TS 类型假环、Python/JS 延迟环误升级、Python 动态导入漏环。候选符合固定源码预期，真实 side-effect 环和具名导入对照保留。新增八组覆盖同一行不同语句、glob 目标、resolve hint/未解析、Python 上下文、两种 verbatimModuleSyntax 设置和同语句多次 JS/Python 加载。TS 擦除预期用真实 TypeScript 5.9.3 编译核对，未执行生成代码，也未用结果回填原生事实。

glob 原始模板与实际展开目标分别保留。有展开目标的模板不重复计 unknown；未匹配模板仍显示为未解析 pattern。原生本来就有展开目标，旧公开重解桥接无法取到；相对 Archify 现有提取器，这是扩展能力。

新桥接已省去重复索引、alias 和目标解析；JS 也移除动态上下文 join map 与模板文本重解析，直接使用 AST。消费者实际移除来源过滤、事件聚合、字节身份和执行标记后，分别重现假环、重复计数、不同语句丢失及延迟环误升级，因此保留必要适配。隔离副本移除 Python 跨作用域写保护后，负例产生一条不应存在的 loader 边；该删除未进入候选。

## 成本与检查范围

同一原生 runner、锁定源码/配置，一次预热加五次交替测量；计时只包围 analyze::run，排除输出序列化和清单核验。RSS 为 macOS 单个原生进程最大驻留集。中位数如下：

| 输入 | 原生分析 ms，前 → 后 | 最大 RSS MiB，前 → 后 |
| --- | ---: | ---: |
| Flask，24 个 Python 文件 | 11.132 → 10.908 | 13.125 → 13.203 |
| Archify 后端，40 个 MJS 文件 | 20.435 → 20.696 | 22.484 → 22.391 |

两组观察基本持平，未作显著性或大仓库推断。新语义使 imports 分别从 370→372、448→444，不能当作等量工作的提速比较，也不能凭条数判断准确率。

最新未改 basta crate 为 333 项通过；单独 iterator 补丁为 335 项通过；完整候选 crate 为 358 项通过。完整 Rust workspace 的 release/locked 测试为 2,250 passed、0 failed、16 ignored；workspace 全目标 clippy -D warnings 和 cargo fmt --all --check 通过。这是 jscpd Rust 工作区检查，不能改称 Archify 全仓测试。
