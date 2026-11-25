---
title: "Code Analysis 产品讨论与设计方案: 9. 界面实施决策（2026-10-14）"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Code Analysis 产品讨论与设计方案: 9. 界面实施决策（2026-10-14）."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-4.md
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-product-plan-6.md
---

# Code Analysis 产品讨论与设计方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-product-plan.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Code Analysis 产品讨论与设计方案: 9. 界面实施决策（2026-10-14）.

## 9. 界面实施决策（2026-10-14）

采用“架构画布 + 一个统一阅读栏”：总览、组件、问题和源码作为四个阅读页面，复用同一容器并提供逐层返回。桌面画布为阅读栏预留空间；窄屏通过 View diagram / Show analysis 切换画布与阅读页面。

- 总览先给规则模板生成的结论，再展示最多三个优先项。覆盖信息和图例默认折叠。
- 问题页先展示事实及建议下一步，再展示关系图和源码证据。规则编号、完整说明与替代修复方式按需展开。
- 具体证据默认显示九行上下文；无行号的文件入口显示十二行预览，明确区分预览和问题依据。完整源码可展开并返回片段。
- 相关组件高亮，桌面使用现有 Viewer 相机定位并保持缩放。未映射模块保留文件及源码证据。
- 正文使用普通字体，路径、代码和数值使用等宽字体。保留英文界面，暂未加入双语切换或 AI 自动修改。

实现行为以 [Code Analysis Architecture](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/ARCHITECTURE.md) 为准。此次使用真实 AI Voice 工作树重新分析并检查 UI，但其原始架构 JSON 尚有路由校验问题，因此视觉实测复用了已有交付架构页。分析结果为两项警告、两项提示，不代表已确认的运行错误。

验证：最终模块测试 106 项通过、2 项跳过，专项 Chrome 浏览器回归通过。全仓测试运行得到 1934 项通过、32 项失败、92 项跳过；架构比较恢复的一项失败在未修改的 HEAD 基线上也复现，其余全仓失败未在本轮逐项解决。更新后的 ZIP 按仓库 tracked-only 流程生成，并在仓库外解压验证。

## 10. 全仓测试复核与边界检查（2026-10-14）

在 Linux（Node 22）上分别对改动前的 1a55ac68 与 e36a25d 运行 npm test：两者均为 2058 项，1982 通过、76 跳过、0 失败。此前报告的 32 项失败在该环境下不复现，未发现本分支引入的回归；它们可能与当时的运行环境（Windows、浏览器或本机工具链）有关，未保留失败清单，暂无法逐项确认。

随后实现了第 4.3 节的路径 glob 分层规则（见该节）。

此前 Windows 运行的 32 项失败清单（out/ai-voice-overview-real/full-test.log）全部位于比较恢复、归档构建、Windows 8.3 别名、pinned evidence 的 replace ref、更新通知并发和 MCO/Star History 测试，没有 code-analysis 相关项，与上面的结论一致。

边界检查在 AI Voice 上试用：按 entry（main.py、scripts/）、ui、voice（asr/tts/wakeword/voice_lock/avatar）、llm、tools、foundation（utils/、config.py）六层和五条“下层不依赖上层”的规则，得到 3 项，均为函数内的延迟导入：utils/memory.py → llm（记忆抽取调用 LLM）、utils/voicelines.py → tts/wakeword（语音播报合成与终止词检查）、tools/weather/openmeteo.py → asr/wakeword（复用 ASR 的地名纠错与语音匹配）。前两项属于放在 utils 中的功能代码，第三项可把共用的语音匹配下沉到基础层。结果精确、无明显误报；分层为推断，需项目作者确认。

## 11. 日常使用：基线、对比、CI 与重新分析（2026-10-15）

- 基线：--baseline 文件按稳定 ID 记录已接受的问题、原因和当时的证据哈希。已接受的问题仍列出，但不计入结论、优先项、图上颜色和 CI 失败；证据变化后显示为“已接受 · 证据已变化”，需要复核；已消失的条目报告为可删除。check --update-baseline 生成或更新基线，保留已有原因。
- 前后对比：每次分析与上一次结果比较，列出新增、修复和证据变化的问题，写入 review.json，总览显示“自上次分析以来”。
- CI 命令：archify code-analysis check <repo>，无需架构图；--fail-on 设定失败级别，--new-only 只对新增问题失败；退出码 0 通过、1 门禁失败、2 无法分析。
- 重新分析：分析在子进程中运行，结果先写入新目录、成功后替换，上一轮保留为 analysis.previous 用于对比；总览的 Re-analyze 按钮无需重启服务，失败时保留上一次结果。架构 JSON 或配置变更仍需重启。

在 AI Voice（重建的源码树）上验证：首次运行 16 项警告失败；写入基线后通过；新增一个复杂函数后，--new-only 只对该函数失败。

## 12. JS/TS 函数复杂度（2026-10-15）

JS/TS 提取器（extract/ts/functions.mjs）按与 Python 对齐的口径记录每个函数：if/else if、条件表达式、各类循环、catch、非默认 case、&&/||/??（含赋值形式）各 +1，可选链不计；else if 与 catch 不增加嵌套。具名函数、方法、构造器、访问器以及赋值给名字的箭头函数单独记录；匿名回调并入外层函数，模块顶层的回调以 <callback of 调用名> 单独记录。同一段逻辑在两种语言中得到相同的复杂度和嵌套深度（有对照测试）。阈值沿用 15/5 与 25/6。

在 archify 自身（1245 个源码函数）上标记 12%，其中多数目录为 5–9%，与 Python 接近；bin/archify.mjs 因有 10 个超过 200 行的函数达到 20%。最高为 renderers/workflow/workflow-compiler.mjs 的 createReadableLayout（复杂度 165）。

## 用户目标与当前完成情况

目标收敛为：用户快速看懂哪里存在冗余、哪些地方违反项目约定，核实证据后交给 AI 优化，再检查修改效果。下述新增能力与顺序属于建议，尚未实现。

已实现的基础包括：项目总览及最多三个优先项；统一阅读栏中的问题、组件与源码导航；文件和模块循环、高耦合枢纽、Python/JS/TS 函数复杂度、配置驱动的架构边界检查；稳定 finding ID 与局部证据哈希；基线接受状态；子进程重新分析、失败保留上一轮结果；前后结果比较与无架构图的 CLI 检查。

尚未交付的核心价值包括：重复代码定位与对照；项目编码规范诊断接入；可直接交给 AI 的优化任务；生成 diff、验证及结果复核。现有复杂度与耦合信号不能代替重复检测，也不能直接证明代码写得不规范。当前没有完整的变更影响分析、混合语言合并分析或浏览器报告独立入口；可使用无需架构图的 CLI 检查。

## UI 判断与调整方向

统一阅读栏、前三项优先项、折叠次要信息的方向值得保留，无需重建整套界面。当前代码 overlay/inject.mjs 的问题页顺序为解释、建议、定位按钮、关系图、代码证据。已有 out/ai-voice-overview-real/unified-overview.png 和 unified-problem.png 显示：在 1280×720 下关系图占据主要空间，问题证据位于更下方。它们是此前版本的视觉证据，不作为当前 HEAD 的新截图。

建议把主流程调整为：

1. 总览先回答“优先处理哪里”，每项直接给出文件/函数、观察到的事实、维护影响和建议动作；不要只用严重级别与复杂度数值表达价值。
2. 问题页默认先展示最小代码证据，再展示具体优化建议；依赖关系图和指标解释按需展开。重复问题采用两个位置的代码对照。
3. 增加“复制 AI 优化任务”作为初期主动作；支持后续勾选少量相关问题。源码、完整指标和架构图继续用于核实。
4. 未检查的关键类别在总览用一行明确提示，例如“重复代码、项目编码规范尚未检查”；详细覆盖信息仍折叠。新增规则后动态计算提示。
5. 大量问题时提供类别筛选、文件/函数搜索及分页或渐进加载；已接受项默认收起，避免淹没待处理项。

可用性验收建议：让未参与开发的用户在真实仓库中，于 30 秒内指出一个优先位置及理由，于 60 秒内找到代码证据并导出 AI 任务。时间是后续试用目标，本次未做用户测试。
