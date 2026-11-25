---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 10. 推荐落地路线"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 10. 推荐落地路线."
relates_to:
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design.md
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design-6.md
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 10. 推荐落地路线.

## 10. 推荐落地路线

### MVP：先解决“知道有更新，但不骚扰，也不装错”

建议 4–6 周完成：

- 支持 Git/HTTPS archive/local 三类源，至少覆盖 Codex、Claude、Cursor、OpenCode 的目录 adapter。
- 建立 skill-release.json、lock v1、source identity、commit/tree/content SHA。
- 手动 check --dry-run 和每天一次后台检查；24h + jitter。
- 候选更新收件箱、导航 badge、按 skill_id@digest 去重。
- 展示 SKILL.md、scripts/hooks/MCP、来源和权限的结构化 diff。
- 默认模式：官方/验证源 Prompt，社区 Git Prompt，本地 Manual；MVP 不做静默自动激活。
- 下一会话原子激活，保留 previous，支持手动回滚。
- 检测本地 dirty，禁止静默覆盖。

MVP 验收指标：

- 同一候选在 30 天内最多产生 1 条活跃 inbox 事件。
- 六个 Agent 共用一个 Skill 时只生成 1 条用户提醒。
- 100% 安装都有不可变 digest 和来源记录。
- R2 条件 100% 阻断自动激活。
- adapter 安装失败不改变当前可用版本。

### V1：可信低风险自动更新

- 补齐 Gemini、Copilot、VS Code Agent Plugin adapter，并能委托原生 updater。
- Publisher key/signature、组织 allowlist、channel/constraint/pin。
- R0 自动 staged，下一会话激活；每日/每周摘要。
- 兼容矩阵、依赖求解、reload/restart 编排。
- 激活健康检查、自动 rollback、失败 digest quarantine。
- Snooze、Skip this version、Recent updates、审计导出。

### 进阶：面向团队和 marketplace

- Registry advisory/revocation 通道与强制 quarantine 策略。
- 灰度发布：1% → 5% → 25% → 100%，按加载失败、rollback、用户拒绝率自动暂停。
- 透明日志、可验证构建、签名轮换、SBOM/脚本依赖扫描。
- 团队策略：可信 publisher、自动更新窗口、最大版本跨度、冻结期、紧急例外。
- 多设备同步“策略”，但不跨设备复制 secret 或本地批准令牌。
- 语义评估：对高影响 Skill 在隔离样例任务上跑回归 eval，再进入 R0/R1。

## 11. 监控指标与防打扰预算

| 指标 | 目标方向 | 用途 |
|---|---|---|
| 每用户每周主动提醒数 | 下降；建议普通更新 ≤ 1 个摘要 | 衡量打扰 |
| badge 打开率 / 更新执行率 | 上升 | 衡量提醒是否有用 |
| 发现到安全修复激活时间 | 下降 | 衡量安全时效 |
| 自动更新失败率 | < 0.5% 起步目标 | 决定是否扩大 R0 |
| 更新后 24h rollback 率 | < 1% 起步目标 | 发现坏版本 |
| R2 误放行率 | 0 | 安全红线 |
| 重复事件率 | 0 | 验证 eventKey 去重 |
| 多 Agent 重复提醒率 | 0 | 验证控制面聚合 |
| 长期 stale 且有高危 advisory 的 Skill 数 | 下降并告警 | 避免 pin/skip 掩盖风险 |

自动更新只有在来源可验证、diff 可解释、激活可回滚、失败可观测四项同时成立时才应扩大范围。

## 12. 最终产品建议

推荐默认体验是：后台每天检查，平时不弹；一个更新中心聚合所有 Agent；可信且无能力扩张的更新可在用户 opt-in 后于下一会话静默生效；新增脚本、权限、MCP、来源或不兼容变化必须持久提醒并重新批准；任何更新都能看到来源、digest、diff、目标 Agent 和回滚入口。

这套设计不是复制某一家，而是以 GitHub gh skill 的 provenance/pin/preview/dry-run/confirm 为控制面骨架，组合 Claude 的信任分层与会话边界、Gemini 的逐扩展 auto-update 与 restart、VS Code Agent Plugins 的外部命令确认、Cursor 的 marketplace 更新复审、Vercel skills 的 canonical copy 与跨 Agent adapter 思路，再补上当前市场普遍缺失的统一提醒状态、权限 diff 和真正回滚。

## 官方来源索引

- [Agent Skills Specification](https://agentskills.io/specification)
- [OpenAI Skills & Plugins](https://developers.openai.com/codex/skills-and-plugins)
- [OpenAI: Package your plugin](https://developers.openai.com/plugins/build/plugins)
- [OpenAI: Submit plugins](https://developers.openai.com/plugins/deploy/submission)
- [OpenAI Skills API](https://developers.openai.com/api/reference/resources/skills)
- [Claude Code: Discover and install plugins](https://code.claude.com/docs/en/discover-plugins)
- [Claude Code: Plugins reference](https://code.claude.com/docs/en/plugins-reference)
- [Claude Code: Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)
- [Claude Code: Plugin dependencies](https://code.claude.com/docs/en/plugin-dependencies)
- [GitHub Copilot CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)
- [GitHub: Add and update Agent Skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- [GitHub CLI: gh skill update](https://cli.github.com/manual/gh_skill_update)
- [GitHub CLI: gh skill preview](https://cli.github.com/manual/gh_skill_preview)
- [Gemini CLI extension reference](https://github.com/google-gemini/gemini-cli/blob/main/docs/extensions/reference.md)
- [Gemini CLI security/configuration](https://github.com/google-gemini/gemini-cli/blob/main/docs/reference/configuration.md)
- [VS Code Agent Plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md)
- [Cursor Agent Skills](https://cursor.com/docs/skills)
- [OpenCode Agent Skills](https://opencode.ai/docs/skills)
- [OpenCode V2 Agent Skills](https://opencode.ai/v2/docs/skills/)
- [Vercel Labs skills](https://github.com/vercel-labs/skills)
- [Vercel Labs skills update implementation](https://github.com/vercel-labs/skills/blob/main/src/update.ts)
- [Agent Plugins Specification](https://agent-plugins.org/specification)
