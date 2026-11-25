---
title: "Archify Code Analysis 路线图: 尚未实现"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-roadmap.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use Archify Code Analysis 路线图: 尚未实现."
relates_to:
  - by-subject/archify/docs/archify-docs-designdoc-code-analysis-roadmap.md
---

# Archify Code Analysis 路线图

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/designDoc/code-analysis-roadmap.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use Archify Code Analysis 路线图: 尚未实现.

## 尚未实现

- 第二批：C6 重复代码、C7 规范诊断导入、U7 重复对照、U8 类别筛选、U9 规模控制。
- 严重级别：循环依赖标红（error）、单一模块集中度、目录组织规则（organization/\*）、AI 审查结果导入、页面上填理由忽略（见产品计划第 0 节）。
- 第三批：验证回执格式、基于反向依赖的影响范围、页面上的验证状态。
- 交接：发送适配器（/handoff 接口），目前只能复制。
- 页面路径的真实案例和独立用户试用。
- 混合语言分析。
- 架构图与代码的一致性：同一模块被多个组件认领时，finding 会重复、指标会重算，目前没有去重也没有提示（overlay/inject.mjs 的 resolveMapping）；图上连线与真实 import 不做比对。已有的只是“不在图上的模块”和“没有代码的组件”两种提示。
- 合并就绪：#998（labs → dev）处于 open，等 tt-a1i 审核；11/04 与 dev 有 14 处冲突，#1208 已解决冲突内容但以 squash 合入，#998 仍显示冲突，需再用 merge commit 同步一次 dev。#1007 的 CI 全仓 3206 通过、0 失败，但 #998 描述里的测试证据对应旧 head afe300c6，需要更新。还有两条 Codex P2 意见未处理：Python match 分支里的 import、受控制流保护的 CommonJS require() 都被当成立即加载，可能把本应是 info 的循环报成 warning。

上游状态（10/20）：codex/code-analysis-module 的 PR #979 已于 10/19 通过 #1007 合入 labs/code-analysis；labs/code-analysis → dev 的 PR #998 处于 open。本机工作区另有未跟踪的 Claude outputs/ 和一个 MCO receipt。

11/04：#1205（产品计划第 0 节）、#1206（Atlas 与入口检查）、#1207（Atlas 3D 原型）已合入 labs/code-analysis；#1208（同步 dev）已以 squash 合入，内容已同步，但 #998 仍显示冲突。

## 三、路线图

五个阶段按“先让已有的东西可用、可合并，再加新检测，最后让结果可信”排列。每个阶段末尾有一个门槛，过了再进下一阶段。

路线图：5 个阶段，5 个门槛

阶段自上而下执行，右侧是进入下一阶段的门槛。底部虚线框里的事项不排期，等试用反馈再定。

| 阶段 | 做什么 | 为什么 |
| --- | --- | --- |
| 0 收尾与对齐 | 推动 #998 审核：更新 PR 描述里的测试证据，处理两条 Codex P2 意见；和 tt-a1i 约定进入 dev 的条件；核对 README；用 merge commit 再同步一次 dev，清掉 #998 的冲突 | #979 已合入 labs、CI 已绿，剩下的是让 #998 被接受；留在 labs 用户拿不到 |
| 1 页面闭环与试用 | 用页面按钮重走 AI Voice 案例；混合语言让用户选；拆分 inject.mjs；修复模块被多个组件重复认领；循环依赖改为红色（error）、页面上填理由忽略 warning；2–3 人试用 | CLI 只证明了引擎；试用反馈要在做第二批界面前拿到；同一问题挂两个组件会让试用者不信任报告 |
| 2 规范诊断导入 | 通用外部诊断格式；ESLint / Ruff 只导入已有结果；接入任务生成器；类别筛选与搜索；图与代码一致性提示（重复认领、图上漏画或多画的依赖、不在图上的模块）；CodeRabbit 等 AI 审查结果走同一格式、默认 warning；单一模块集中度（用现有模块图和函数度量） | 最便宜、最确定；格式可给重复检测复用；lint 数量大，必须同时有筛选；一致性检查只用现有数据，补上“AI 画图”和“代码事实”之间的接缝 |
| 3 重复代码 | 先用 jscpd 在 3 个以上仓库校准门槛，再决定是否自写；重复组稳定 ID；双位置对照与分页；目录组织规则（organization/\*）同批在真实仓库校准误报。自写原型（7 行窗口，在 Archify 上找到 369 对）可作对照 | 误报率和阈值是最大的不确定项，先拿数据 |
| 4 修改后验证 | 首轮交付：用上一轮任务 JSON 关联相邻两次分析，分别记录 finding 变化及用户报告的项目检查；工作台和 CLI 均可生成回执 | 区分“未再检出”“无法下结论”和“用户报告通过”；反向影响范围、独立验证及更多用户复测仍待推进 |
| 之后 | 一键发送到编码 AI、多语言合并、批量导出 | 按试用反馈决定是否值得做 |

## 四、风险与取舍

| 风险 | 可能的后果 | 应对 |
| --- | --- | --- |
| 长期停在 labs，dev 快速变化 | 每次同步都要解冲突、重建 archify.zip，精力花在合并上 | G0 约定毕业条件；每个阶段结束都同步一次 dev（11/04 的一次同步就有 14 处冲突，含 archify.zip 重建） |
| 重复检测误报多 | 用户很快不再信任整个报告 | 先用现成工具校准门槛；不用告警数量衡量效果 |
| lint 结果数量淹没优先项 | 前三优先项被几百条风格告警挤掉 | U8 筛选与 C7 同时交付；优先项排序中给规范类单独权重 |
| Claude / Codex 分工的交接成本 | 你作为整合者，每批要处理两份交接材料和共享文件冲突 | 拆分 inject.mjs 后减少共享接缝；保留契约 + fixture 先行的做法 |
| 全仓测试本地不绿 | 无法证明本功能未引入回归，阻碍进入 dev | #1007 的 CI 已全绿（3206 通过、0 失败）；#998 要在最新 head 上重新给出证据 |
| 过早做一键发送 | 状态机和宿主兼容吃掉一整个阶段，换来的只是少一次粘贴 | 后置，按试用反馈决定 |

有意接受的取舍：短期不支持混合语言合并，不自动运行项目命令，不做综合质量分。代价是用户要自己提供 lint 结果、自己选语言；好处是每一条结论都能追溯到具体证据。

## 五、待决问题与下一步

需要你或作者拍板的问题：

- \#998 的合入条件：作者是否接受以默认关闭的内置模块进入 dev（PR #352 曾讨论做成独立工具）？
- C6 是否接受引入 jscpd 一类的第三方依赖？这会影响 archify.zip 的体积和许可证清单（THIRD_PARTY_NOTICES.md）。
- 试用者从哪里找：核心群里没参与开发的成员，还是同事？
- 第二批起是否继续 Claude / Codex 分工？
- 循环依赖改为 error 后，原本只报 info 的模块循环和 Java 循环会让 CI 开始失败：是否要求已有项目先写基线再升级？其余严重级别的待决事项见产品计划 0.6。

本周可以做的事：

- [ ] 用 merge commit 再同步一次 dev（#1208 是 squash 合入的），确认 #998 不再冲突
- [ ] 更新 #998 描述里的测试证据，指向最新 head
- [ ] 在 #998 上请 tt-a1i 说明进入 dev 的条件
- [ ] 处理 #998 上两条 Codex P2 意见（Python match、CommonJS require 的条件导入判定）
- [ ] 用页面按钮重走一遍 AI Voice 案例
