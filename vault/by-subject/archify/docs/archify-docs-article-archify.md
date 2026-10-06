---
title: "让 AI 画架构图不难。难的是决定不画什么。"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/article-archify.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use 让 AI 画架构图不难。难的是决定不画什么。."
relates_to: ["archify-docs-article-archify-2"]
---

# 让 AI 画架构图不难。难的是决定不画什么。

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/article-archify.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use 让 AI 画架构图不难。难的是决定不画什么。.

> [!IMPORTANT]
> 这是基于 Archify v2.6 的历史文章，用于保留当时的设计背景，不代表当前功能、命令或产品边界。最新能力与安装方式以 [README](../README.md) 为准；仍然有效的架构取舍以 [ROADMAP](../ROADMAP.md) 为准。

![Archify cover — 左边自动布局死路，右边手动布局活路](article-cover.jpg)

一条命令：

```
node renderers/architecture/render-architecture.mjs web-app.json web-app.html
```

跑完你会得到一个独立的 HTML 文件。打开浏览器，深色/浅色一键切换。PNG、JPEG、WebP、SVG 四种导出，4x 原生光栅化，复制到剪贴板就能贴进 Notion 或 GitHub README。

看起来只是一张架构图。但打开浏览器你会注意到，这图不是均匀的方格阵列。

Auth Provider 飘在 AWS 区域的左上角外面——它不是 AWS 的资源。S3 放在 CloudFront 下方而非旁边——这是层级关系，不是同级关系。security-group 的虚线边界精确地画在 30px padding 处。

这些不是样式。是布局。

---

**Archify 是一个让 Claude 用自然语言画技术架构图的 Skill**。支持五种图表类型——Architecture（系统架构）、Workflow（工作流水线）、Sequence（调用时序）、Data Flow（数据管线）、Lifecycle（状态机）。每种都有独立的 JSON Schema、独立的渲染器、独立的布局规则检查。项目从 Cocoon AI 的 v1 分支重写而来，目前 v2.6，MIT 协议。

但这篇文章关心的不是功能列表。我关心的是一个设计决策——Archify 明确拒绝了自动布局引擎。而且这个拒绝不是"我们还没做"，是"我们实验验证了，这条路不通"。

---

## 一个实验：换 CSS 不换布局，能差多远？

Archify 的 Roadmap 里有一段不常出现在开源项目中的文字：

> **Auto-layout (dagre / elk-js) is a dead end for archify.**

为了验证这个判断，作者做了一个盲测实验。

原始实验用了五张真实 Mermaid 流程图，每张渲染三个版本：

- **版本 A**：原生 Mermaid，dagre 布局，默认主题。
- **版本 B**：同样 dagre 布局，但换上 archify 的深色配色、JetBrains Mono 字体、slate-900 背景。布局不动——只换皮。
- **版本 C**：archify 手动布局——Claude 分配语义类（`c-frontend`、`c-backend`、`c-security` 等），手动摆放坐标，archify CSS 是最后一步。

原始 15 张截图打乱、去标签，盲评 1-10 分。2026-09-01 因其中两个来源仓库没有可核验的再分发许可，当前仓库已移除这两组输入和衍生物，仅保留 3 图、9 张截图；因此原始 5 图实验无法再从当前 HEAD 完整复现。

结论写在 `experiments/v3-mermaid-validation/RESULT.md` 里，只一行：

> **C looks good; A and B both don't look good. B is not meaningfully better than A.**

换 CSS 不换布局，审美差距**无法弥合**。B 不比 A 更好看。一张均匀网格涂上更好的颜色，仍然是一张均匀网格。

![三列盲测对比：A=原生Mermaid 4分 · B=Mermaid+archify CSS 4分 · C=archify手动布局 9分](article-experiment.jpg)

这就是为什么 ROADMAP.md 里用了"dead end"这种词——不是因为 dagre 或 elk-js 不好，而是因为 Archify 的审美**不来自配色，来自空间叙事**。Auth Provider 为什么放在外面？S3 为什么比 CloudFront 低 30px？虚线边界为什么是 30/50 padding？这些都是 Claude 的判断。去掉布局判断，就去了产品骨头。

相应的，Roadmap 里 P1（Mermaid 解析器引入 dagre 自动布局）打了 **KILLED**。P3（end-to-end 解析管线）、P4（IR → Mermaid 输出、C4 输入）同样。

另外一个要命的问题也在 Roadmap 里写清楚了：

> **"Prettier Mermaid renderer" is already taken.** lukilabs/beautiful-mermaid 有 15 套主题（Tokyo Night、Catppuccin、Nord、Dracula），8.1k stars。Mermaid 11.14 自己加了 Neo/Redux 主题、ELK 布局、Hand Drawn 风格。做"更好看的 Mermaid"是已经被占领的赛道。

Archify 选的是一条更窄但更硬的路：**让 Claude 做信息架构决策，而不只是往布局引擎的输出上刷 CSS。**

---

## 不是"人类在环"，是"判断在环"

![Archify 渲染管线：自然语言 → Claude 推断空间关系 → JSON IR + Schema 验证 → 类型化渲染器 + 布局规则检查 → 独立 HTML](article-pipeline.jpg)

这句话你可能在别的 AI 工具文章里看过："人机协作"、"人类在回路中"。太模糊了——谁在回路里？做了什么事？

Archify 的回路里有一个具体的决策者：Claude。它做一件事——**从语义推断空间关系**。

举个例子。你要画一个 Web 应用架构：

```
用户说：AWS 上跑着 Next.js 前端、Go 后端和 PostgreSQL。
前端通过 CloudFront 分发，缓存打在 S3 上。
所有流量经过 WAF，auth 走独立 Identity Provider。
```

dagre 会怎么做：六个节点排成两行三列。整齐、均匀、无聊。

Claude 的答案——当 Archify 让它自己决定坐标时：S3 放在 CloudFront 下方而非旁边，因为"缓存打在 S3 上"意味着**层级关系**而非**同级关系**。Identity Provider 故意浮在 AWS region 边界外面，因为它不是 AWS 的资源。WAF 画在整个入口处。PostgreSQL 和 Go backend 靠得更近，因为它们高频交互。

这不是配色问题。这是**对"谁依赖谁"、"谁在外面"、"什么应该靠在一起"的空间翻译**。

![左：dagre 均匀网格 · 右：Claude 语义布局 —— auth 浮出边界、S3 在 CDN 下方、backend 靠紧 database](article-layout-compare.jpg)

这个设计哲学在 Archify 的架构上有个精确的落点：**类型化渲染器不是自动布局引擎**。

Workflow、Sequence、Dataflow、Lifecycle 四种模式的渲染器有预定义的 lane/stage/row 网格。它们告诉你哪些坐标是合法的——但是 Claude 仍然决定把哪个节点放进哪个泳道、哪个阶段、主路径上放哪些步、连接线走哪条 route。渲染器给的是约束，不是解。

举个具体的例子——layout-rules.test.mjs 里的一条断言：

```
节点重叠 → 报错："/nodes/3 (label: 'Data Cache') overlaps /nodes/5 (label: 'CDN Edge')"
标签越界 → 报错并给出数值阈值
跨泳道重叠 → 报错并命名两边的泳道名
```

这四种错误的返回格式不是随意写的。它们的格式专门服务于一件事——**让 LLM 能自我修复**。每条错误消息包含 JSON path、违规的两个对象名、超出的数值或合法范围。Claude 读到这种错误后，可以自己修正 JSON 并重新渲染，不需要人介入。

不是"人类在环"。是"判断在环"。人类提供的是判断——API 架构师理解"Identity Provider 不是 AWS 资源"——AI 负责执行判断（选坐标、定距离、调间距）并接受约束检查。

---
