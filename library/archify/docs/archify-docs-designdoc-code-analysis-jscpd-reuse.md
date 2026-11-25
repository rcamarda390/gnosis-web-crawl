---
title: "jscpd 额外复用与性能复核"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-reuse.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use jscpd 额外复用与性能复核."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-reuse-2.md
---

# jscpd 额外复用与性能复核

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-reuse.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use jscpd 额外复用与性能复核.

本记录补充 [C6 接入说明](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd.md) 与[讨论 #1230](https://github.com/tt-a1i/archify/discussions/1230)。当前产品接入方案为：以完整 [#1301](https://github.com/tt-a1i/archify/pull/1301) 的五个 adapter 保留六语言依赖、调用与语言范围，用另行安装的 jscpd 5.4.3 提供默认关闭的 C6。basta 图桥接及本地原生 fork 继续作为独立研究，不随本轮产品接入交付。

以下调查、性能表和证据计数消融固定在 jscpd 5.4.2 与 labs/code-analysis@bf0a29e7664f52973d06a8e6a608df2db1ecbd39 的历史候选上；单独标明的 5.4.3 图合同实验也有自己的源码和范围。它们均不能改标为 #1301 + 5.4.3 六语言 C6 的最终结果，当前组合仍须按[验证方法](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd.md)记录自己的回执。

## 历史复用调查（5.4.2）

| 职责 | 已验证的现成能力 | 决策 |
| --- | --- | --- |
| 重复检测 | exact、consistent；另有可选 AST/gap 检测 | 当前 C6 使用现成引擎，避免新增自研算法。 |
| 函数 CC | LSP jscpd/complex-function，functionLimit=0 可取全部被识别函数 | 纠正“只有文件 CX”的早期概括；不能无损替换当前函数指标，见下方反例。 |
| 克隆基线/增量 | fingerprint 计数、baseline、按 HEAD/配置/版本重建的 changed 流程 | 单独的新增重复 CI 可直接复用；不替代统一的多规则接受理由、证据变化、不可比原因及 task。 |
| 依赖图 | 已编译运行独立 Rust bridge，导出 modules/symbols/imports/references，并用公开 resolver 复算目标 | 可用于符号引用和死代码能力；现有 import facts 不能直接替换，见下方语义、范围和快照验证。 |
| 边界/基础检测 | 复制越界、unused-file、unused-export；已有 summary 的文件 CX/规模 | 复制越界与 JS 死代码正负例通过，适合后续新增规则。复制边界不同于当前 import 分层边界。 |
| 函数身份/范围/深度、Tarjan/hub/入口、证据/task | 未获得对应的等价公共输出和完整产品契约 | 当前保留；不为替换少量 hash 而额外引入 SARIF 联表。 |

官方契约依据：[LSP complexity](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/docs/editors.md#complexity)、[baseline 计数](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/rust/crates/cpd-reporter/src/baseline.rs#L178)、[basta RunResult.graph](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/rust/crates/basta/src/analyze.rs#L26)、[复制越界与死代码说明](https://github.com/kucherenko/jscpd/blob/db415b5d7cc34d72a324fe5eae2147646dc3558b/docs/rust.md)。所用 gitHead 的关键源码已与 v5.4.2 核对一致。

函数 CC 的最小实测反例是 a ? b : c 报 2、等价 a?b:c 报 1，以及 value?.case 报 2、普通属性 value?.item 报 1。Flask 的 363 个运行时实现全部对应上；另 6 个 Archify 对象是 overload 声明。363 项中 351 同值、12 不同：9 项属于内层作用域政策，3 项涉及 f-string 决策漏计。不能把所有差异都解释为阈值不同，也不能将对齐比例称为准确率。函数 LSP 还缺完整末行、qualname、nesting 与 deepestLine。

## Rust 图 API 的实际适配

独立的[原生合同实验](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract.md)在 5.4.3 基线上验证了两个本地补丁：公开原生 resolved import iterator，以及保留来源、语句位置和执行语义。该实验的 16 组输入、133 项消费者检查通过，新桥接省去重复索引/alias/目标解析；这些是固定实验的结果，尚未成为上游已发布 API，也没有用于替换本轮 #1301 提取器。完整替换仍涉及调用库存、语言工具链/配置、未解析分类、包初始化和来源快照。下文保留 5.4.2 的原始调查与成本。

固定同一 gitHead，独立桥接直接调用 basta::analyze::run，没有修改上游。公开图确实有模块、导入绑定、符号起止位置、引用和可达性。import_targets 与内部别名组装函数是私有的，真实 compile-fail 验证了这一点；桥接使用公开语言 resolver 和 alias parser 复算目标。这个字段只表示公开 API 的复算结果，尚未证明与私有目标数组等价，尤其不覆盖 glob 展开边。

| 验证点 | 实测结果 | 对替换的影响 |
| --- | --- | --- |
| 记录含义 | JS fixture 导出 32 条 Import 记录；同一语句可以有多个绑定和合成 side-effect，普通路径字符串也可能产生可达性关系 | 不能把记录条数当依赖语句数，也不能直接统计耦合或循环。它为保守死代码可达性服务。 |
| 导入语义 | 原始 import / require / dynamic 分类、lazy / conditional 标记未完整保留；显式 .js 路径的 TS type-only 样例旁另有非 type-only 合成关系，无扩展名对照正常 | 直接映射会改变运行时依赖图；要区分源码事实与可达性补边，不能泛化成所有 type-only 都有问题。 |
| Python | 静态、相对导入可解析；本例 importlib.import_module 的字面量和变量调用均未记录，TYPE_CHECKING / conditional / lazy 未保留 | 动态导入与运行时边过滤需要补充；Archify 对 package initializer 的隐式边也需保留。 |
| 解析覆盖 | TS paths 别名装配有效；JS ./pkg 的 package.json main 本例未解析，Archify 可解析；Python src-layout 两者均能解析叶文件 | 不能把单工具当作正确答案，需逐项按语义合同验收。 |
| 位置与失败 | 有导入起点，无导入完整末位置；未解析目标为 None，未区分外部、越界或未知；坏 JS/Python 有 parseFailed，Java 未入图 | 当前 import 消费者只要求行号，缺末位置不是硬障碍；仍需语句起点、未解析分类和显式覆盖报告。 |
| 快照 | 固定副本不受原始文件后续修改影响；移除 tsconfig 等辅助配置会改变别名结果 | 复用时应连同解析配置捕获，不能只暂存 sourceText。 |

该版本公开的格式为 JS/JSX/TS/TSX、Python、Vue、Svelte、Astro；这不是 jscpd 重复检测器的全部语言列表。此次只验证了代表性的 JS/TS/Python 合同，未验收框架语义与 glob。

现有提取器也有待补项：JS 条件分支内的 require 本例未标 conditional；from pkg.missing import Absent 的预期包含已知包初始化文件，但双方输出均未保留该边。39 行语义对照保留这些不匹配，没有把双方一致当作正确或计算成准确率；应列入后续解析合同确认与修复。

成本也已实测：basta 0.3.2 是 publish=false 的工作区 crate，需固定源码构建。macOS arm64 的独立 release bridge 为 5,634,720 bytes（5.37 MiB），只链接系统库；运行预编译桥接不需要安装 Rust 或模型。首次隔离安装 Rust 1.97 用时 32.0 秒，cargo build --release -j2 用时 207.4 秒；构建工具链、Cargo 缓存和 target 共约 1.54 GiB，属于开发构建环境，不能当作用户运行包体积。跨平台构建、发布和接口升级维护仍需安排。

## Rust 图 API 的实际适配 (cont. 1)

上述结果可供后续评估符号、引用、unused-file / unused-export 等新增能力。它们不等于 #1301 的源调用契约，也没有成为本轮采用 native fork 的决定。当前保留各语言标准工具的事实路径、模块归属、架构映射和产品规则；jscpd 只接入 C6 重复 token 检测。
