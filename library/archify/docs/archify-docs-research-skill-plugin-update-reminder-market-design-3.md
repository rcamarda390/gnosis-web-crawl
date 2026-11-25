---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 3.1 检查、下载、安装、激活、提醒必须解耦"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 3.1 检查、下载、安装、激活、提醒必须解耦."
relates_to:
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design.md
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design-2.md
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design-4.md
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 3.1 检查、下载、安装、激活、提醒必须解耦.

## 3.1 检查、下载、安装、激活、提醒必须解耦

来源事实。 Claude Code 会在启动后延迟检查，更新落盘但当前会话不切换，只给一次 reload 提醒；Gemini CLI 的扩展变化也要重启会话才生效；VS Code Agent Plugins 则把自动检查与外部安装命令的显式确认分开。来源见上表。

综合推断。 用五个独立时间点建模：

1. checked_at：何时查询远端。
2. staged_at：何时下载到隔离区并完成校验。
3. approved_at：自动策略或用户何时批准。
4. activated_at：何时对新会话/宿主生效。
5. notified_at：何时真正打扰用户。

检查频繁不等于提醒频繁。后台每天检查一次完全可以只在每周摘要里提醒一次。

## 3.2 来源信任决定默认策略

来源事实。 Claude Code 对官方 marketplace 默认开启自动更新，对第三方/本地 marketplace 默认关闭；Copilot CLI 对 first-party marketplace 在会话启动时更新，而第三方需显式 autoUpdate: true；VS Code Agent Plugins 的 npm/PyPI 外部来源永不自动更新，需要用户确认命令。[Claude 自动更新](https://code.claude.com/docs/en/discover-plugins#configure-auto-updates)、[Copilot 更新选项](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference#copilot-plugins-update-options)、[VS Code Agent Plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md)

综合推断。 默认策略不应只按 semver major/minor/patch 判断，应先按 source_trust：

- official-managed：可允许低风险更新自动 staged/activated。
- verified-publisher：用户 opt-in 后才自动。
- community-git：默认 Prompt。
- local/path/external-command：默认 Manual；更新源或命令变化必须重新确认。

## 3.3 不可变身份比版本字符串可靠

来源事实。 Claude 的版本解析可落到 Git commit SHA 或 archive SHA256；gh skill 用目录 tree SHA 判断远端是否改变；Vercel Labs skills 也用 skillFolderHash/digest；OpenAI Hosted Skills 的版本对象不可变。[Claude 版本管理](https://code.claude.com/docs/en/plugins-reference#version-management)、[gh skill update](https://cli.github.com/manual/gh_skill_update)、[Vercel update source](https://github.com/vercel-labs/skills/blob/main/src/update.ts)、[OpenAI Skills API](https://developers.openai.com/api/reference/resources/skills)

综合推断。 version 用于人类理解和兼容策略；真正的安装身份必须是不可变的 resolved.commit_sha、resolved.tree_sha 或 resolved.content_sha256。校验和证明“下载内容与声明一致”，但不证明发布者可信，二者不可混为一谈。

## 3.4 固定版本、通道和依赖约束是稳定性工具

来源事实。 gh skill 支持指定 tag/SHA 与 pin；Claude marketplace 可通过不同 ref/marketplace 表达 stable/latest 等通道，插件依赖可用 semver 约束，自动更新时解析满足约束的最高版本；Gemini CLI 有 --pre-release。[GitHub Skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)、[Claude 发布通道](https://code.claude.com/docs/en/plugin-marketplaces#version-resolution-and-release-channels)、[Claude 依赖](https://code.claude.com/docs/en/plugin-dependencies)、[Gemini Extension reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/reference.md)

综合推断。 用户设置应同时支持：channel = stable|beta|nightly、constraint = ^1.4、pin = immutable digest。Pin 是“明确保持现状”，Skip 是“只忽略这个候选版本”，Snooze 是“稍后提醒”；三者语义必须分开。

## 3.5 当前会话不热替换

来源事实。 Claude Code 和 Gemini CLI 都把扩展更新推迟到 reload/restart/下一会话生效。来源见上表。

综合推断。 Agent 会话已经加载了 Skill 名称、描述乃至正文，半途中热替换会造成同一任务前后规则不一致。默认应在会话边界原子切换；只有纯静态资产且宿主明确支持时才考虑热刷新。

## 3.6 高风险变化需要重新同意

来源事实。 Claude marketplace 的命令来源和 headersHelper 等高风险配置变更需要精确批准；无同意的后台更新会被跳过并进入错误状态。Skill/Plugin 本身可能以用户权限执行代码，官方要求只安装可信来源。[Claude marketplace command sources](https://code.claude.com/docs/en/plugin-marketplaces)、[Claude plugin security](https://code.claude.com/docs/en/discover-plugins#security)

GitHub 同样明确警告，Agent Skills 并不由 GitHub 验证，可能包含 prompt injection、隐藏指令或恶意脚本，建议安装前先 preview；这也是独立 Skills 不应默认无感更新的重要事实基础。[GitHub: Add and update Agent Skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)、[gh skill preview](https://cli.github.com/manual/gh_skill_preview)

综合推断。 需要批准的边界应是“能力或信任发生变化”，而不是“版本号变化”：新增脚本/hooks/MCP、扩大网络/文件/命令/secret 权限、更换发布者或源、改变安装命令、降低宿主兼容置信度，都应暂停自动更新并展示 diff。

## 3.7 check、preview、apply 必须是不同操作

来源事实。 gh skill preview 可以不安装就查看 Skill 文件和内容，gh skill update --dry-run 只报告候选，交互更新先列出再确认。相反，Vercel Labs skills 当前源码把 check、update、upgrade 都路由到同一 runUpdate，发现变化后会重新安装，只有上游删除另行确认。[gh skill preview](https://cli.github.com/manual/gh_skill_preview)、[gh skill update](https://cli.github.com/manual/gh_skill_update)、[Vercel CLI routing](https://github.com/vercel-labs/skills/blob/main/src/cli.ts)、[Vercel update implementation](https://github.com/vercel-labs/skills/blob/main/src/update.ts)

综合推断。 更新控制面的 API 和 UI 必须严格区分：

- check：只取元数据、解析 candidate，不写宿主目录。
- preview/diff：可下载到隔离缓存，但不激活。
- stage：验证后准备不可变内容。
- apply/activate：明确改变宿主状态。

任何名为 check/dry-run 的入口都不能产生安装副作用，这是自动提醒服务可被用户信任的前提。
