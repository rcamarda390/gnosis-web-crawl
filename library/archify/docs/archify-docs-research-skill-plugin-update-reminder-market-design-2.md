---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 2. 市场对比矩阵 (cont. 1)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 2. 市场对比矩阵 (cont. 1)."
relates_to:
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design.md
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design-3.md
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 2. 市场对比矩阵 (cont. 1).

## 2. 市场对比矩阵 (cont. 1)

| 生态/工具 | 对象与更新触发 | 版本、来源与完整性 | 提醒与生效 | 用户控制 | 官方证据与主要缺口 |
|---|---|---|---|---|---|
| Gemini CLI Extensions / Skills | Extension 可包含 agent skills；安装时 --auto-update 逐扩展 opt-in，也可 update 单个/全部。独立 Skill 可从 Git/本地安装，但公开 CLI 文档未见 gemini skills update | gemini-extension.json 有 name/version；Git 来源可指定 ref；支持 --pre-release；migratedTo 可迁移更新源。独立 SKILL.md 无强制 version | Extension 管理变化在 CLI 重启后生效；独立 Skill 上游提醒未见公开机制 | 安装 Extension 时可选自动更新、预发布；可启用/禁用扩展；企业安全配置可限制 Git 扩展 | [Gemini CLI extension reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/reference.md)、[Managing Agent Skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/using-agent-skills.md)、[安全配置](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md)。缺口：公开文档未说明提醒节流、权限 diff、完整性摘要和 rollback UX |
| VS Code Agent Plugins | Agent Plugin；自动更新开启时约每 24 小时检查，也可手动检查 | marketplace 安装有信任确认；插件可能包含 hooks/MCP；npm/PyPI 外部来源不自动更新 | marketplace 更新可自动；外部来源只显示 Update，点击后仍需确认才运行安装命令 | 全局更新策略和插件管理入口；可启用、禁用、卸载 | [VS Code Agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md)。优势是明确区分“受控包”和“外部安装命令” |
| Codex / ChatGPT Plugins | Plugin 是 skills/connectors 的安装包；公开商店发布时，Skill 是提交时快照；修改后需重新扫描、审阅并提交新版本 | plugin manifest 可声明版本和精确 Git/NPM 来源；提交链路会扫描和审核 Skill | 官方公开资料描述了发布与审核，但未建立本地已安装 Skill 的自动检查 cadence/提醒节流 | 发布者提交 release notes，审核后选择发布；连接服务与授权权限分开 | [Skills & Plugins](https://developers.openai.com/codex/skills-and-plugins)、[打包 Plugin](https://developers.openai.com/plugins/build/plugins)、[提交与发布](https://developers.openai.com/plugins/deploy/submission)。缺口：客户端更新提醒、permission diff 和自助 rollback 未见公开约定 |
| OpenAI Hosted Skills API | 服务端 Skill 版本对象 | 版本不可变，并有 default/latest 指向 | API 原语，不是本地 Codex Skill 更新提醒 UI | 调用方选择版本 | [OpenAI Skills API](https://developers.openai.com/api/reference/resources/skills)。可借鉴不可变版本，但不能当作 Codex 本地更新机制的证据 |

## 2. 市场对比矩阵 (cont. 2)

| 生态/工具 | 对象与更新触发 | 版本、来源与完整性 | 提醒与生效 | 用户控制 | 官方证据与主要缺口 |
|---|---|---|---|---|---|
| Cursor | 启动时发现本地/插件 Skill；UI 支持从 GitHub 导入。公共 Marketplace 的首次发布和每次更新都人工审核；团队 Marketplace 可跟踪分支并在 push 后最多约 10 分钟内 re-index | Skills 可含脚本、引用和资产；Marketplace 审核是发布侧 gate，不等同于客户端签名 | 可在 Customize > Skills 查看；团队 re-index cadence 不能推断成客户端每 10 分钟检查 | 团队发布有 Default Off、Default On、Required | [Cursor Agent Skills](https://cursor.com/docs/skills)、[Plugins](https://cursor.com/docs/plugins)、[Marketplace security](https://cursor.com/help/security-and-privacy/marketplace-security)、[Plugin help](https://cursor.com/help/customization/plugins)。缺口：Skills 文档未说明 installed-vs-latest 提醒、固定版本、校验、diff 或回滚 |
| OpenCode | 从项目、用户以及 Claude/.agents 兼容目录发现 SKILL.md；V2 另支持本地目录和 HTTP catalog | 稳定版接受 compatibility、metadata；V2 catalog 有 opaque version 和文件列表，但无 checksum/signature；V2 明确 portability 字段不执行兼容门 | 原生 skill 工具按需加载；V2 catalog 可刷新缓存 | 可对 Skill 工具设权限或禁用 | [OpenCode Agent Skills](https://opencode.ai/docs/skills)、[OpenCode V2 Skills](https://opencode.ai/v2/docs/skills/)。缺口：稳定版未见 provenance/更新提醒；V2 也未见 pin、diff、签名、确认或回滚。autoupdate: "notify" 是 OpenCode 主程序更新，不是 Skill 更新 |
| Vercel Labs skills | 跨 Agent CLI；npx skills update 手动更新 project/global/specific Skills；推荐一份 canonical copy 再链接到多个宿主 | lock v3 记录 skillFolderHash/skillPath；GitHub 来源比较最新目录 tree SHA，well-known 来源比较 digest | 命令发现变化后直接用内部 add -y 重新安装；没有官方后台 reminder 服务 | 支持 scope 和指定 Skill；无法自动检查的来源会报告原因 | [Vercel Labs skills](https://github.com/vercel-labs/skills)、[项目架构与 lock 字段](https://github.com/vercel-labs/skills/blob/main/AGENTS.md)、[更新实现](https://github.com/vercel-labs/skills/blob/main/src/update.ts)。关键边界：源码把 check、update、upgrade 路由到同一更新流程，check 不是只读 dry-run；优势是宿主覆盖广，缺口是安全 diff、逐项确认、按版本抑制和 rollback |

## 2. 市场对比矩阵 (cont. 3)

| 生态/工具 | 对象与更新触发 | 版本、来源与完整性 | 提醒与生效 | 用户控制 | 官方证据与主要缺口 |
|---|---|---|---|---|---|
| Agent Plugins 开放规范 | 定义可携带 Skills、MCP、hooks 等的跨 Agent Plugin 格式 | $schema 是机器可判定的格式兼容门；可选 version 推荐 SemVer | 安装、分发、启用、更新和 UI 被明确划为 client-managed | 由各客户端自行实现 | [Agent Plugins Specification](https://agent-plugins.org/specification)、[Plugin package boundary](https://agent-plugins.org/plugin-authors/build-an-agent-plugin)。说明市场为什么仍需要统一更新控制面：规范没有统一签名、checksum、提醒或回滚协议 |
