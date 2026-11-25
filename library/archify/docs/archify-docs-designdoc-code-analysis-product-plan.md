---
title: "Code Analysis 产品讨论与设计方案"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis 产品讨论与设计方案."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-2.md
---

# Code Analysis 产品讨论与设计方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis 产品讨论与设计方案.

日期：2026-10-14

最新复核：2026-10-17，codex/code-analysis-module / 3c4c4766200fa959ca5cd399d1d7bcb37820af8e。当前完成状态和下一步建议以第 13 节为准；第 2–8 节保留最初讨论背景，其中单语言限制、重复检测缺失仍成立，但“需重启才能重新分析”“JS/TS 未测量函数”等描述已被后续实现取代。

2026-11-04：第 0 节是当前的产品决定摘要（检查优先级与严重级别，以及 0.7 的三类视图），优先于第 13 节的交付顺序；其余各节为讨论背景与实现记录。

实施分工：Codex 负责 UI 与前端验收，Claude 负责分析引擎、数据接口与 AI 任务逻辑。

讨论基线：codex/code-analysis-module，提交 1a55ac68（与本地 upstream/labs/code-analysis 引用一致）。

本文整理本次讨论，供后续选择方案和实施使用。新增分析能力与阶段安排仍是建议；界面已按第 9 节的决策实现统一阅读栏，其余方案不代表已实现的产品契约。

## 0. 摘要：检查优先级与严重级别（2026-11-04）

产品决定：分析首先回答“代码有没有必须处理的问题”，再回答“哪里人维护起来吃力”。颜色只按这两类区分，不再按规则各自定级。下述目标级别与新增规则除标 🟢 的项外均为待实现，现状一栏以 labs/code-analysis（34c99b6f）为准。

完成标记：🟢 表示已在 labs/code-analysis（34c99b6f）实现，并已对照源码核对（2026-11-04）；没有标记的项尚未实现。

## 0.1 级别的含义

| 颜色 | 级别 | 含义 | 处理方式 |
|---|---|---|---|
| 红 | error | 结构性的恶性问题，例如循环依赖。代码能跑，但模块无法独立理解、测试和修改，且会随时间扩散。 | 应当修复。可写入基线并说明原因，但界面与报告持续标红，不随基线变绿。 |
| 黄 | warning | 运行和 AI 阅读都没有问题，但人阅读、维护吃力：冗余、集中度过高、可读性差、目录不分类，以及 AI 审查工具报出但属于业务逻辑的问题。 | 用户审查后可以忽略，必须填写原因；证据变化后重新提示复核。 |
| 蓝 | info | 信号，供阅读时参考，不要求处理。 | 不计入结论与 CI 失败。 |

红色的含义是“必须处理的结构问题”，不是“已证明运行时会失败”。第 2 节的边界仍然成立：导入循环反映静态结构与潜在初始化风险，不证明运行时必然失败，文案保持这一口径。

## 0.2 第一优先：严重问题标红（error）

现状：目前没有任何规则产出 error，循环依赖全部低于红色。本节各项均未实现。

| 规则 | 现状级别 | 目标级别 |
|---|---|---|
| coupling/import-cycle，模块顶层导入构成的文件循环 | warning | error |
| coupling/import-cycle，仅由延迟、条件或动态导入构成的循环 | info | warning（结构耦合存在，但不在加载时触发） |
| coupling/import-cycle，Java 结构循环 | info | error |
| coupling/cycle，模块级循环 | info | error |

改动范围与影响：

- 规则级别改动需要提升规则版本（ruleVersions），否则前后对比会把级别变化误读为新增或修复问题。
- 总览结论、优先项排序、组件着色（overlay 的 red / amber / blue）、图例文案和 AI 任务的影响说明随之调整；当前 red 的图例文案是“an error was reported”，需改为循环依赖的说明。
- CI：check 默认 --fail-on warning，循环原本是 warning 的仓库不受影响，原本为 info 的模块循环和 Java 循环会开始导致失败。需要在变更说明中写明，并建议已有项目先用 --update-baseline 记录现状。
- 调整（2026-11-13，coupling/import-cycle 规则版本 3）：Java 类之间的循环降为 warning。Java 类按需加载，不存在加载顺序风险，类之间互相引用（如 JPA 父子实体）也是常见写法，这与 Rust 文件循环为 info 的理由同类。Java 包之间的循环（coupling/cycle，模块按包划分）仍为 error。
- 实测参考：LangChain libs/core（2775506）有一个 17 个模块的模块循环和两个文件循环（其中一个 41 个文件），目前全部是 info，改后为 error。

## 0.3 第二优先：维护负担标黄（warning）

以下各项共同的规则：级别为 warning，用户审查后可以忽略（见 0.4），所有判断附 file:line 证据。依赖命名、文本模式等启发式判断的规则，confidence 设为 0.7 并在说明中写明判断方法。

代码冗余（redundancy/duplicate-block，新增）：未实现，概览中列为“duplicate code”未检查。

运行没有问题，AI 读也没有问题，但同一段逻辑改一处漏一处，人维护吃力。按第 13 节 B 的方案，先做有最小长度门槛的 token 级完全重复，忽略格式与注释，默认排除测试、生成代码和第三方代码；展示全部位置、两处对照和重复行数。相似但业务不同的代码不自动合并，由人或 AI 判断。

原型参考：claude/atlas-showcase-demos 分支的 experiments/atlas-showcase/pro/build-signals.mjs，以 7 行归一化窗口在 Archify 上找到 369 对重复块，约占非第三方代码的 2.1%；最大的一处是 bin/preview.mjs 与 renderers/shared/cli.mjs 之间 18 行相同的文件打开逻辑。原型只做实验，阈值和误报尚未在真实项目上标定。

单一模块集中度过高（coupling/concentration，新增）：未实现；🟢 现有 coupling/hub（warning）已覆盖其中“双向都多”的情况。

现有 coupling/hub 只覆盖“被很多模块依赖、同时依赖很多模块”的情况（默认 fan-in 与 fan-out 都 ≥ 5），覆盖不到只进不出的核心模块和体量过大的模块。新规则在以下任一条件成立时报告，阈值可配置并在证据中回显：

- 传递依赖者占全部模块的比例过高（对应 analyzers-architecture.md 中的 static reach / impact/high-reach，建议默认 50%）；
- 单个模块占仓库代码行数或函数数的比例过高；
- 单个文件过大（建议默认 1,500 行）。

只报告事实与原值，不推断“应当拆分”，是否拆分取决于业务职责。Archify 自身的参考：其余 19 个模块中有 16 个直接或间接依赖 renderers/shared；bin/archify.mjs 一个文件 7,323 行。

AI 审查误报：业务逻辑不应更改（外部结果导入 + 审查后忽略）：外部结果导入未实现；忽略与复核复用已实现的基线（见 0.4）。

CodeRabbit 等 AI 审查工具可能把有意为之的业务或工作流逻辑报成错误。这类结果不应当触发修改，但需要可见、可追溯：

- 导入外部审查结果作为 finding，代码为 external/<工具>，保留原工具的规则、原文和位置；级别统一为 warning，不直接标红。格式优先支持 SARIF；CodeRabbit 没有标准导出格式，候选做法是通过 GitHub API 读取它在 PR 上的 review comments，需先确认可行性与权限。
- 用户审查后选择“这是业务逻辑，保留”，必须填写原因，写入基线；之后该项不计入结论与 CI 失败，但仍列在已接受中。
- 🟢 证据（evidenceDigest）变化时重新提示复核，避免业务逻辑被修改后旧的忽略理由继续生效。
- 🟢 同一忽略能力适用于本模块自己的 warning，例如有意保留的复杂分支。

可读性差、没有按工程目录分类（organization/*，新增）

| 规则 | 检测 | 证据 |
|---|---|---|
| organization/mixed-roles | 一个文件同时承担入口/命令行或文件读写，以及视图、模型或领域逻辑（没有 MVC 式分层） | 命中各类职责的行，例如 process.argv、process.exit、文件系统调用 |
| organization/folder-roles | 一个目录里混放三种以上职责的文件 | 每种职责的文件列表 |
| organization/generic-name | util、helpers、misc、common 等不说明内容的文件名 | 文件路径与大小 |
| 🟢 coupling/internal-leak | 其他模块绕过入口文件直接引用内部文件（缺少接口抽象） | 每一条越过入口的 import |

职责判断依赖命名和文本模式，属于启发式，confidence 为 0.7。原型参考同上：Archify 中有 15 个文件混合了命令行或 I/O 与其他逻辑；8 个渲染器在加载时读取 process.argv，其中 7 个调用 process.exit。
