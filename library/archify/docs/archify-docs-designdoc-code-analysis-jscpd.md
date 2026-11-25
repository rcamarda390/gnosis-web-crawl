---
title: "C6：jscpd 后端接入"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use C6：jscpd 后端接入."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-2.md
---

# C6：jscpd 后端接入

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-jscpd.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use C6：jscpd 后端接入.

讨论：[Code Analysis C6：采用 jscpd 的实测调研与后端接入方案 #1230](https://github.com/tt-a1i/archify/discussions/1230)。本轮以完整 [#1301](https://github.com/tt-a1i/archify/pull/1301) 源码 2877c1576610fe171c562f37cc53c5d6bb77e91a 为集成基底，采用 jscpd 5.4.3 提供默认关闭的 C6。JavaScript、TypeScript、Python、Java、Go、Rust 共用这一重复检测接入；依赖、调用、函数指标与语言范围仍由 #1301 的五个 adapter 提供。

这是本地集成候选的设计说明，合入状态与最终验证以对应 PR/CI 回执为准。[额外复用与性能复核](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-reuse.md)和[图合同调查](by-subject/archify/docs/archify-docs-designdoc-code-analysis-jscpd-graph-contract.md)保留历史研究；本轮采用 jscpd 的重复检测功能，不接入 basta native fork 或替换语言提取器。下文标注为 5.4.2 的校准、性能与消融数据均来自旧基线 labs/code-analysis@bf0a29e7664f52973d06a8e6a608df2db1ecbd39，不代表本轮版本的结果。

## 解决什么

本次把重复 token 的识别交给 jscpd 5.4.3，补齐发现、双侧证据、基线、重新分析与 AI 任务导出的后端闭环。现有依赖解析、调用模型、语言范围、循环、耦合、架构边界和函数复杂度检测继续使用 #1301 路径；前端对照视图另有范围。

复用现有检测器可以避免维护另一套 tokenizer 和 clone 搜索算法；Archify 仍负责模块范围、来源快照、稳定身份、结果解释和证据失效判断。jscpd 匹配相似 token，不能判断两段代码是否必须共享业务语义。

## 接入边界

- 默认关闭。用户另行安装 jscpd 5.4.3 的原生可执行文件，在 duplicates 配置中启用；C6 不自动下载或安装检测器。
- 支持 JavaScript、TypeScript、Python、Java、Go、Rust。CLI 选择 ts|py|java|go|rust，其中 ts 同时覆盖 JS/TS；每次运行使用一个 adapter 已捕获的源码范围。Go/Rust 的构建条件、cfg/features、排除文件和不完整类型信息仍由原 adapter 报告，C6 不扩大该范围。
- 各语言提取依赖继续保留：Node parser 包、Python 解释器、Go 工具链及 Rust 的 Cargo/rustc 和锁定 helper 依赖。Java 使用 Node 的 java-parser，无需 JDK。Rust helper 的首次编译可能获取其锁定依赖；这与另行安装 jscpd 是不同步骤，详见 [使用说明](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/USAGE.md)。
- 使用已有提取器捕获的源文本和模块文件集合构建临时输入，不重新扫描工作区。角色排除沿用配置；vendor、解析失败、不支持的扩展名和超限文件有明确的省略记录。
- 默认 weak / exact、50 tokens、5 lines。consistent 是用户显式选择的另一种标识符匹配策略。完整配置及 CLI 用法见 [USAGE](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/USAGE.md#duplicate-code-c6-optional)。
- 只消费原生 JSON 的 pair、坐标和 analyzed inventory，不猜测传递闭包，也不把一个多成员组扩成所有两两组合。两个出现位置可以位于同一文件。
- 将原生 UTF-8 byte offset 转换为 UTF-16 offset 和一基列号，并与快照内的行、列相互校验。文件路径必须属于临时输入清单。
- ID 区分文件、所在符号、片段内容和相同片段的出现次数；在前方增加行或增加不相关 finding 不改变 ID。改变片段内容或同内容出现次数可能产生新 ID。
- 双侧完整行范围分别绑定证据。唯一且未改动的片段可独立移动；相同副本数量变化、歧义移动、任一侧修改或删除会使旧证据失效。
- 记录选中、实际分析和省略的文件。覆盖不完整、工具或配置变化、扫描范围变化时，比较不宣称“可以直接对比”。工具缺失、版本错误、超时或无效报告均使分析失败，保留已有输出及服务的上一轮成功结果。

## 验证方法

验证覆盖可选工具关闭时不执行、故障保留旧输出、服务重新分析失败与恢复、真实 Unicode/CRLF 坐标、同文件双侧、多个独立重复块、阈值与覆盖，以及导出任务后修改源码再用同配置分析。六语言的正负例使用真实 jscpd 5.4.3，并确认 C6 关闭时的依赖、调用和语言范围未被替换。默认测试不要求机器安装 jscpd；真实工具用例需要显式提供二进制，未提供会报告跳过。

```sh
ARCHIFY_TEST_JSCPD=/absolute/path/to/jscpd npm --prefix archify/modules/code-analysis test
ARCHIFY_TEST_JSCPD=/absolute/path/to/jscpd npm run test:full
```

Python 用例沿用已有的 BAUIFY_PYTHON 选择器；Go/Rust 用例仍需相应工具链与 helper 依赖。2026-11-10 在 macOS arm64、Node 22.23.0、官方 npm 平台包 jscpd 5.4.3 上对提交 1ceace958d96a0d69f8050c2787291356d5a14fd 完成本地组合验证：Code Analysis 模块 507 passed、0 failed、0 skipped；仓库 npm run test:full 为3,543 passed、0 failed、143 skipped，另有生成物检查通过。跳过项保留其浏览器/平台等环境条件，不能称为这些路径也已验收。

六语言 API 正负例使用默认50 tokens / 5 lines，覆盖双侧源范围、Java/Go/Rust Unicode与CRLF、调用事实保留及任务验证；Java另串联移动、基线和重新分析。源码与解包 ZIP 另经42次公开 CLI 调用，核对原有facts/graph/非C6 findings不变、两端任务证据有效及源码/ZIP输出一致。CLI 控制例显式使用40 tokens / 5 lines：其中Python重复片段只有49 tokens，低于默认阈值时应省略，未填充源码或修改默认值以制造结果。

ZIP 已按官方 Node 22 / zlib 1.3.1-e00f703 重建，当前 SHA-256 为 cd3f30422438abe995295decb6fc7a32830cccba52237109fd58b2ece45aee91。完整CI的模块分片安装固定5.4.3，避免真实工具检查静默跳过。远端CI和其他平台须保留各自结果，不用本地回执替代。

首次远端 CI 暴露新增 Rust 用例误设 offline=true：空缓存无法获取锁定 helper 依赖，模块分片及其 Node 22 汇总门失败。空 CARGO_HOME 精确复现后，仅把该测试恢复为允许 helper 获取锁定依赖；目标项目 metadata 仍固定 offline/no-deps，源码不会被编译。修复后的冷缓存单测和六语言整文件分别为1 passed、6 passed，均无失败或跳过。该修正提交 03e56fa1097c2fa49554cef24cb58a7548b3e467 的 ZIP 相比前版只有测试文件改变，411个条目一致，远端 CI 已通过。后续页面高亮属于新的展示改动，使用独立浏览器证据，不将早先全量回归、42次CLI或性能数据改标为新跑的结果。

简化检查移除了adapter内重复的ignore判断，抑制由evaluator唯一调用点负责；再移除外层抑制会误运行不存在的工具。超时回归明确区分版本探测和扫描启动；隔离副本移除进程组清理后，测试因扫描子进程仍存活而失败，因此保留该生命周期保护。
