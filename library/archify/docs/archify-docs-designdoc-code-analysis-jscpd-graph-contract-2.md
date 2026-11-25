---
title: "jscpd 图复用：原生合同实现与迁移边界: 整体迁移仍需补齐"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-graph-contract.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use jscpd 图复用：原生合同实现与迁移边界: 整体迁移仍需补齐."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract-3.md
---

# jscpd 图复用：原生合同实现与迁移边界

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd-graph-contract.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use jscpd 图复用：原生合同实现与迁移边界: 整体迁移仍需补齐.

## 整体迁移仍需补齐

- TS import-equals 等语法、继承 tsconfig 和项目选项、glob 的 bundler eager 策略。
- 原生 None 的 external/outside/unknown 分类；当前适配使用显式占位计数。
- source/config 快照与文件清单来自同一分析上下文，Python 包初始化隐式边的口径一致。
- 框架与真实项目覆盖；references 是名字读取，不能称为精确调用图。

该实验完成的是原生库补丁和独立桥接，尚未发布上游 API，也未整体替换 Archify 产品 collector。函数、符号、文件角色仍由实验中的现有提取器提供。模块归属、配置语义、循环/hub/入口/边界规则、ID、证据和 task 是独立职责。只迁移 imports 不能删除 TypeScript 依赖及函数 pass。新增字段影响外部 Rust Import 字面量；basta 为 publish=false 工作区 crate，补丁不宣称已发布稳定 API 兼容。

当时的本地候选分为 01-resolved-imports.patch、02-import-provenance.patch；在干净 b82d841 基线上依次应用后，五个改动文件与候选逐字节一致。实验回执、原始输出、消费结果、消融与成本记录由贡献者独立保留；共享复查须提供对应的固定源码、命令和回执，本机实验目录不是仓库内已交付的证据入口。该研究由 Codex 与 GPT-6.1-Sol（max）子代理完成，不代表维护者接受或人工评审结论。

上游未改基线：[Graph](https://github.com/kucherenko/jscpd/blob/b82d84186389590fed0813d005391f3b8147dcfa/rust/crates/basta/src/graph.rs)、[Import](https://github.com/kucherenko/jscpd/blob/b82d84186389590fed0813d005391f3b8147dcfa/rust/crates/basta/src/model.rs)、[JS](https://github.com/kucherenko/jscpd/blob/b82d84186389590fed0813d005391f3b8147dcfa/rust/crates/basta/src/lang/javascript.rs)、[Python](https://github.com/kucherenko/jscpd/blob/b82d84186389590fed0813d005391f3b8147dcfa/rust/crates/basta/src/lang/python.rs)。本地新增接口以补丁为准。

## 初始调查记录：jscpd 5.4.2

以下至文末保留初始调查及当时的建议，版本为 db415b5d7cc34d72a324fe5eae2147646dc3558b，消费者是基于 Labs bf0a29e7664f52973d06a8e6a608df2db1ecbd39 的本地 C6 候选。结论来自固定源码和隔离实验，不代表其他版本、#1301 或整体准确率排名。8 组输入条件实际运行了 8 次桥接、8 次现有提取、40 次现有建图和规则评估；2026-11-10 复核了 168 项输入散列，相关源码与保存的实验输入未变。

## 实际要替换哪一层

| 层次 | 初轮 Archify 实现（Labs 基线） | 当时评估的 basta 迁移边界 |
| --- | --- | --- |
| 语言语法与基础解析 | JS/TS 使用 TypeScript Compiler API；Python 使用标准库 AST | 当前已经在复用成熟 parser。basta 使用 OXC/Ruff，换工具不能直接算作删除自研 parser。 |
| 导入事实提取 | 语句种类、目标、名称、运行时/类型/延迟/条件标记、未解析计数 | 可以迁移的主要层，但原生投影必须保留这些语义。 |
| 文件归属与模块图 | package/depth/groups、角色排除、模块边聚合 | 继续承担产品配置语义。basta 的 Module 是一个文件。 |
| 检测与闭环 | 循环、hub、入口、架构边界、ID、证据、review/task | 成熟事实源仍可供这些消费者使用；更换事实源不要求更换产品规则。 |
| 新增信息 | 初轮 JS/TS symbols/calls 为空；Python symbols 是顶层首次绑定 | basta 可以补充符号、引用和 unused 信号；references 是名字读取，不是精确调用图。 |

JS/TS 的导入和函数复杂度共用现有 AST。只迁移 imports，仍不能删除 TypeScript 依赖和函数分析 pass。Python 也仍需函数指标与动态 loader 语义。完整 #1301 已提供多语言 bounded call model 和语言范围，不能沿用初轮“calls 为空”的状态判断替换成本。是否减少维护应按最终能删除的职责判断。

## 已执行的消费者反例与正常对照

实验保留现有源码快照、functions、symbols 和文件角色，只把 imports 换成公开桥接记录的朴素转换，再调用真实 buildGraph、evaluateGraph 与循环规则。目标使用公开 resolver 复算。这里验证的是拟议适配器对现有消费者的影响，未修改产品或上游。

| 两文件样例 | 按源码语义的预期 / 现有提取 | 朴素转换后 |
| --- | --- | --- |
| main 只导出字符串 './b.js'；b 真正 import main | 无导入环 | 出现模块级循环 warning：字符串被当成 main→b 导入。 |
| TS import type { B } from './b'；b 反向静态导入 | 无运行时环 | 正确，无运行时环。保留这一正常对照。 |
| 同一类型导入改用 './b.js'，实际文件仍为 b.ts | 无运行时环，双方均能解析目标 | 额外非 type-only 保活关系形成假运行时环。触发条件包含显式源码扩展名。 |
| Python 函数内 import b，b 反向 import main | 延迟循环 info | 丢失 lazy 后成为模块级循环 warning。 |
| JS 函数内 import('./b.js')，b 反向 import main | 延迟循环 info | 字面量 dynamic 被投影为 namespace，转换后成为 warning。 |
| Python 模块级 importlib.import_module('b')，b 反向 import main | 模块级循环 warning | 缺 main→b，漏报循环。 |
| 两侧真实 bare side-effect import | 模块级循环 warning | 能发现循环；用于保护过滤策略。 |
| 一句导入两个名字，另一文件反向导入 | 同一循环，2 条语句边 | 循环仍在，totalImports 变为 5；模块 fanIn/fanOut 仍为 1。 |

warning 表示当前规则识别到模块级环，不能证明程序一定初始化失败；延迟循环 info 也不能证明安全。模块结构图和架构边界可以有意保留类型依赖，表中判断针对文件级运行时循环。

两项简化已实际尝试：

1. 按文件、行、目标去重，能修正多绑定造成的数量变化，不能去掉普通字符串形成的假边，也不能恢复执行语义或缺失边。模块 fanIn/fanOut 原本按不同邻接模块计数，不会仅因同一对模块有重复记录就增大。
2. 删除全部 SideEffect，可以去掉部分保活边，但同时删掉真实 import './polyfill.js'，使正常对照中的环消失。因此不能将它作为通用适配。

根因发生在原生事实投影：普通源码路径字符串、某些 require、require.resolve 和真实 side-effect 进入相同类别；ImportKind 表示绑定形式，而 static/dynamic/require/export 表示语句行为。字段改名无法完整恢复已合并的来源。basta 的保守策略用于避免死代码误删，有其自身用途。

## 哪些问题可以薄适配解决

- 文件路径、ID、名称及位置可以转换；按语句聚合最好有 statement identity，单按行不能区分分号隔开的语句。
- 私有 import_targets 不会阻止采用：普通目标已能通过公开 resolver 复算。公开只读 (import, target) iterator 可进一步删除桥接中重复的索引/别名装配。glob 展开目标尚未验证等价。
- sourceText 可沿用 Archify 已捕获的快照，再交给公开 AnalyzeInput.source。解析配置、文件清单必须来自同一上下文。
- 当前 import schema 和任务只要求引用行，不要求导入末行。完整末位置不应列为当前替换的硬阻碍；多行语句仍需保留原语句起始行。
- Python 包初始化边可根据已解析目标和文件清单补充，现有策略约 20 行，不需要再实现 parser。缺失叶模块时的初始化边口径仍待确认。

Python 顶层绑定还有独立迁移机会：以 TOP_LEVEL 过滤原生符号，再映射到 file/name/kind/line，已有冻结样例从 26 条筛成 25 条，与现有 25 条首绑定一一相同。但无赋值的 x: T 在两边的源码处理不同，尚未做运行验证；迁移前应确认“声明”和“值已绑定”的区别，保护部分初始化诊断。不能只按 parent 是否为空来筛选顶层。
