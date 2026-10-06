---
title: "让 AI 画架构图不难。难的是决定不画什么。: 决心不做什么，比做了什么更难"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/article-archify.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use 让 AI 画架构图不难。难的是决定不画什么。: 决心不做什么，比做了什么更难."
relates_to: ["archify-docs-article-archify"]
---

# 让 AI 画架构图不难。难的是决定不画什么。

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/article-archify.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use 让 AI 画架构图不难。难的是决定不画什么。: 决心不做什么，比做了什么更难.

## 决心不做什么，比做了什么更难

翻 Archify 的 ROADMAP.md 和 CHANGELOG，最惊讶的不是它做了什么，是它**公开拒绝了多少东西**。

| 被拒绝的功能 | 理由 |
|---|---|
| dagre / elk-js 自动布局 | 实验证明 auto-layout + CSS 不比原生 Mermaid 更好 |
| Mermaid 解析器管线 | 同上的实验结论 |
| `?exportScale=N` URL 参数 | 诱导用户选低质量的缩放下采样，而项目已经有 4x 原生光栅化 |
| gzip+base64 分享链接 | XSS 向量，URL 长度限制，大家已经接受了"发 HTML 文件" |
| 色盲安全调色板 | 维护负担过重，CSS 变量系统使下游 fork 在约 30 行内就能完成 |
| 缩放/平移 UI | 浏览器原生双指缩放和 Cmd+滚轮已经可用 |
| 字体嵌入光栅导出 | 每文件增加约 150KB，收益有限 |
| PDF 导出按钮 | Cmd+P 自带打印样式表（`@page landscape`） |
| 多语言 UI | 保持界面极简，国际化交给下游 |

这些决策每一项都带着成本意识。gzip+base64 分享听起来方便——但一旦做了，就要一直维护 XSS 防护，还要处理 URL 长度在各个平台上的表现差异。"发 HTML 文件"在今天已经很自然了——Slack 传文件、GitHub 上传、邮件附件——再叠一层 base64 包装，增加的复杂度买回来的便利微乎其微。

另一类决策更有意思——"我们已经有了更好的替代方案"。4x 原生光栅化比 `?exportScale=N` 质量好得多；浏览器 Cmd+P 比内置 PDF 按钮稳定得多；CSS 变量系统比硬编码调色板灵活得多。**做了新东西，就可以不维护旧方案。**

Archify 在这件事上极其诚实。没有任何一项被拒绝的功能挂着"未来考虑"的标签。砍了就砍了，理由写清楚，不留后路。

这种诚实在中国开源项目里少见。大部分项目 Roadmap 里堆满了"计划中"、"考虑中"，Archify 的 Roadmap 却有一整节的 **KILLED**。

![九块"墓碑"——被明确拒绝的 9 个功能，每块写明理由](article-killed.jpg)

---

## 什么情况下它会失效

Archify 的布局哲学有一个硬前提：**负责做布局判断的那个人（或 AI）真的理解架构语义**。

当图太大时，这个前提会崩。一个 30 节点的微服务拓扑、横跨 3 个 region 的部署图——Claude 会在中间某个节点处丢失全局结构，开始随机分配坐标。它不会再被语义驱使，只是机械地在 viewBox 里填满剩余空间。这种时候，dagre 的均匀网格反而更好——至少它不出错。

第二类失效场景是：用户自己描述不清楚。"帮我画个架构图"——然后就没了。Archify 的 SKILL.md 在开头就告诉你，Claude 需要问清楚：组件类型、拓扑关系、安全边界、主要数据流。如果用户说不清楚，问出来的图也不会有信息架构。

第三类失效更微妙：当图的审美**不需要空间叙事**时，Archify 的所有设计都变成了过度设计。一个 4 步骤的审批流画在泳道里很清爽，但为了它走 JSON IR → schema 验证 → renderer 的全套流程，不如直接在 Excalidraw 里拖四个方块。

Archify 不适用于"所有图"。它适用于**那些组件之间的空间关系本身就携带信息的图**。

---

## 那么，Archify 真正值得学习的是什么？

不是配色系统。不是 4x 导出。甚至不是五种图表类型——类型会继续增加。

值得看的是三件事。

**第一，一个 AI 工具的设计哲学可以小到"一个实验结果"。**

Archify 拒绝 auto-layout 不是哲学讨论——是先跑了一个 5 张图的盲测，结果 B 不比 A 好，然后 ROADMAP 里所有跟 dagre 相关的任务集体被杀。设计决策不是从观点出发的，是从一堆截图和评分的表格出发的。这比任何关于"AI 工具该怎么设计"的方法论都可信。

**第二，"知道自己不是什么"比"知道自己是什么"更值钱。**

"Prettier Mermaid renderer is already taken" —— 这句话省了至少三个月的工作。Archify 不跟 beautiful-mermaid 比配色、不跟 Mermaid 11.14 比 Hand Drawn 风格。它选了一个更窄的赛道：信息架构。你画的是架构图，配色只是最后一步，布局才是主角——而布局是 Claude 的理解，不是 dagre 的均匀网格。

**第三，对 AI 来说，"约束"和"自由"不是对立的。**

Archify 的渲染器给你一个 lane/stage 网格（约束），但让你决定每个节点进哪个泳道、每个连接走哪条路由（自由）。Schema 验证会卡你格式（约束），但错误消息格式被专门设计成 Claude 能自动修复（自由）。如果你想让 Claude 稳定在一条特定的布局路径上，给它一个比"随便画"更窄的系统。

---

Archify 的 JSON IR 从第一天就强制声明 `schema_version`。最初五种图都固定为 `schema_version: 1`；现在 Workflow 是明确的例外：v1 继续合法并保持旧版固定布局，v2 则显式选择新的可读性编译器。其他四种图仍固定为 v1。打破性变更触发版本号升级，旧版本永远合法。

这一行比它前面 200 行的 SKILL.md 都更能说明问题。

因为这个字段承认了一件事：今天最好的布局判断，明天可能就不是最好的了。版本号是给未来留的退路——**在不知道明天会更好的情况下，先保证今天不会更差。**
