---
title: "Skill 内置可选更新提醒器：技术设计提案"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案."
relates_to:
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-2.md
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Skill 内置可选更新提醒器：技术设计提案.

> 状态：已被取代。现行行为见 archify/references/update-awareness.md：提醒写入 finalize / deliver 回执并每次重复，--ack 已停用，改为用户明确要求的 --snooze / --ignore。
> 提案版本：v0.1
> 日期：2026-08-28
> 面向对象：Skill 维护者、Agent 集成开发者、安全与发布工程师

## 1. 摘要

本提案设计一个嵌入 Skill 发布包的跨 Agent 更新提醒器。它在用户再次使用 Skill 时低频检查远端发布信息，仅在发现新版本时显示非阻断提醒；提醒成功确认后不再展示同一候选。是否查看变更、何时更新以及是否继续使用旧版本，均由用户决定。

v0.1 的唯一职责是：

> 发现候选版本并让用户感知，不下载、不安装、不执行远端命令、不覆盖 Skill 文件。

该方案用于补足 Codex、Claude Code、Cursor、OpenCode 等宿主中“独立 Skill 已安装，但用户长期不主动检查更新”的场景。它不是自动更新器，也不替代宿主 Plugin/Extension、gh skill 或其他安装管理器。

相关市场调研见：[AI Agent Skills 频繁更新提醒：市场机制与统一方案](by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design.md)。

## 2. 背景与问题

Agent Skills 可以通过 Marketplace、Plugin、跨 Agent CLI、Git 仓库或直接复制目录等方式安装。不同安装方式的更新能力不一致，尤其是直接安装的 SKILL.md 目录，通常没有持续的上游版本提醒。

对于高关注度、频繁发布的 Skill，会出现以下问题：

- 用户长期停留在旧版本，却没有主动打开管理页面或运行更新命令。
- 同一个 Skill 分布在多个 Agent 宿主，维护者难以依赖单一 Marketplace 触达所有用户。
- 在 Skill 内直接执行安装会扩大供应链和权限风险。
- 每次激活都联网或弹出提示，会增加延迟、工具调用和通知疲劳。

本提案以“提醒与更新解耦”为核心：Skill 可以让用户知道有新版本，但用户不作选择时，已安装内容和当前任务均保持不变。

## 3. 目标与非目标

### 3.1 目标

- 在支持本地脚本和网络访问的 Agent 中提供一致的更新感知。
- 检查失败时保持静默，不阻断、不降级用户原任务。
- 同一个候选版本在成功确认展示后不再提醒；正常路径只展示一次。
- 让用户清楚看到当前版本、候选版本、本地固定状态摘要和官方发布说明。
- 将版本检查控制在低频、低流量、可缓存的只读请求内。
- 保持检查逻辑确定、可测试，并独立于模型的版本比较能力。
- 保证提醒事件本身不构成更新授权。

### 3.2 非目标

v0.1 不负责：

- 自动下载、安装或激活新版本。
- 调用 gh skill update、npx skills update 或宿主原生更新命令。
- 修改、替换或删除 Skill 安装目录中的任何文件。
- 解决跨 Skill 依赖、版本约束或回滚。
- 统一 Claude、Codex、Gemini、Cursor 等原生 Plugin 的更新状态。
- 将远端响应中的文本转换为可执行命令。
- 向从未安装过带提醒器版本的旧用户主动推送消息。

## 4. 设计原则与安全不变量

### 4.1 用户决定

提醒器只报告事实和候选版本。用户忽略提醒、选择稍后处理或继续使用旧版本时，不产生任何安装副作用。

### 4.2 非阻断

版本检查不是 Skill 主工作流的前置成功条件。超时、断网、缓存损坏、远端格式错误和运行时缺失均转换为静默结果，随后继续原任务。

### 4.3 本地决策

远端只声明发布元数据。是否显示提醒、是否已提醒过、何时再次检查，均由本地逻辑和本地状态决定。

### 4.4 不执行远端输入

远端 manifest 不包含 updateCommand。提醒器不把远端字符串传给 shell、包管理器、脚本解释器或动态模块加载器。

### 4.5 只写缓存

提醒器仅能写入自己的系统缓存目录。其实现中不提供写入 Skill 根目录、Agent 配置目录或项目目录的路径。

### 4.6 不以版本号作为提醒事件的唯一身份

version 用于比较和向用户解释；远端候选的发布 ZIP SHA-256 用于构造提醒 eventKey，Git tree SHA 用于发布门禁。摘要只能证明候选内容一致，不能单独证明发布者可信。本地快照不保存自身 ZIP digest，避免生成自引用摘要。

## 5. 方案范围

### 5.1 v0.1 支持模式与未来适配器

| 模式 | 触发方式 | Agent 额外工具调用 | v0.1 状态 |
|---|---|---:|---|
| Skill 激活调用 | SKILL.md 在首个候选产物存在后调用独立检查脚本 | 每次激活最多 1 次 | 已实现 |
| CLI/MCP 顺带检测 | 未来由原本必经的 CLI 或 MCP 调用附带检测结果 | 0 | 未实现；需单独评审 |
| 宿主 Hook 调用 | 未来由 SessionStart 或 Plugin Hook 在会话边界调用 | 通常为 0 | 未实现；需单独评审 |

v0.1 只有 Skill 激活调用路径。CLI/MCP 与 Hook 是可复用同一契约的未来适配点，不是当前 Archify 行为；它们不得在未经独立设计、测试和用户可见性评审时接入正常 CLI 输出。缓存只减少网络请求，不能消除当前纯 SKILL.md 模式下的 Agent 工具调用。对短小、纯提示词型 Skill，评审时需要确认该额外调用是否值得。

### 5.2 运行时基线

MVP 建议使用无第三方依赖的 Node.js ESM 脚本，并声明 Node.js 18+ 兼容要求。Node.js 不可用时返回静默结果。若目标用户中缺少 Node.js 的比例不可接受，再评估单文件二进制或宿主专用实现。

## 6. 组件与目录

建议发布包包含：

```text
archify/
├── SKILL.md
├── skill-release.json
└── scripts/
    ├── check-update.mjs
    └── update-contract.mjs
```

外部组件：

```text
https://tt-a1i.github.io/archify/skill-updates/archify/stable.json
<system-cache-dir>/archify-skill/version-<version-sha256-prefix>/committed-<generation>/state.json
```

职责划分：

- SKILL.md：定义何时调用检查器，以及不同状态对应的 Agent 行为。
- skill-release.json：随当前安装版本发布的本地身份快照。
- update-contract.mjs：零依赖纯模块，唯一拥有 SemVer、严格字段、UTC 时间、固定来源和发布说明 URL 契约；运行时、发布门禁和最终包烟测共同复用。
- check-update.mjs：执行缓存、HTTP、版本比较与提醒去重。
- stable.json：维护者发布的最新稳定版元数据。
- committed-<generation>/state.json：按已安装版本分片的完整检查与提醒快照，不随 Skill 更新覆盖；同版本的多个 Agent 共享去重，不同版本互不重置状态。reserved、pending、fenced、cancelled、active-claim、未晋升的 discarded-claim 与退役 claim 只承担并发协调，不是可读状态。
