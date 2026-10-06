---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 7. 各 Agent Adapter 设计"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 7. 各 Agent Adapter 设计."
relates_to: ["archify-docs-research-skill-plugin-update-reminder-market-design", "archify-docs-research-skill-plugin-update-reminder-market-design-5", "archify-docs-research-skill-plugin-update-reminder-market-design-7"]
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 7. 各 Agent Adapter 设计.

## 7. 各 Agent Adapter 设计

| Adapter | 优先策略 | 激活语义 | 特殊处理 |
|---|---|---|---|
| Codex | 对公开 Plugin 走原生 marketplace/审核版本；对 standalone/local Skill 由控制面维护 lock 和内容目录 | 下一会话；宿主支持刷新时再显式调用 | 不把 OpenAI Hosted Skills API 当成本地更新器；本地修改必须 dirty-check |
| Claude Code | marketplace Plugin 优先委托原生自动更新；控制面读取/汇总 marketplace 错误和 reload 状态；独立 Skill 才走通用安装 | `/reload-plugins` 或下一启动 | 保留官方/第三方 marketplace 默认差异；高风险 command/source delta 不绕过原生同意 |
| GitHub Copilot | Plugin 走 Copilot 原生命令；独立 Skill 可复用 `gh skill` provenance/pin/dry-run，或读取同等 lock | 下一会话/宿主重载 | 避免同时让 `gh skill` 与控制面更新同一目录；明确唯一 owner |
| Gemini CLI | Extension 优先调用 `gemini extensions update`；纯 Skill 可由 adapter 安装到被发现目录或封装成 extension | 重启 CLI/extension | 映射 pre-release/channel；尊重 Git extension 安全策略与 enable/disable |
| Cursor | adapter 管理 GitHub 导入或本地 Skill 的 provenance、digest 和原子替换 | 下一次启动/重新发现 | 官方文档没有原生远端更新协议，控制面应成为唯一更新 owner |
| OpenCode | 写入 `.agents/skills` 或 OpenCode 专用目录，并维护独立 lock | 下一会话/重新扫描 | 保留 OpenCode 的 Skill tool 权限；frontmatter 未识别的更新字段放 sidecar，不依赖宿主解析 |
| VS Code Agent Plugins | marketplace 来源尽量委托原生 24h 更新；npm/PyPI/外部命令仍保留显式确认 | 按宿主 reload/restart | 不因统一控制面而绕过外部命令确认 |

Adapter 必须实现统一接口：

```ts
interface SkillHostAdapter {
  discover(): Promise<InstalledTarget[]>;
  validate(release: SkillRelease): Promise<CompatibilityResult>;
  stage(release: ResolvedRelease): Promise<StagedTarget>;
  activate(staged: StagedTarget, boundary: "reload" | "restart" | "next-session"): Promise<void>;
  healthCheck(target: InstalledTarget): Promise<HealthResult>;
  rollback(toDigest: string): Promise<void>;
}
```

## 8. 本地修改、依赖和回滚

### 8.1 本地修改

**来源事实。** `gh skill update --force` 可以覆盖本地修改，但不会删除额外本地文件；Vercel `skills` 的 update 实现会从 lock 中恢复来源并重新执行安装。[`gh skill update`](https://cli.github.com/manual/gh_skill_update)、[Vercel update implementation](https://github.com/vercel-labs/skills/blob/main/src/update.ts)

**综合推断。** 自动更新前计算安装基线与当前目录的差异。若 dirty：

- 默认进入 R2，不覆盖。
- 提供“保留当前并 fork 为 local Skill”“三方合并”“导出 patch 后替换”“放弃本地修改并更新”。
- 自动更新系统自己写入的 adapter/lock 元数据不应被误判为用户修改。

### 8.2 依赖求解

依赖求解要先于提醒：如果 A 的新版本要求 B `^3`，而 B 被 pin 在 `2.x`，通知应是“一组不可满足的更新”，而不是先提醒 A、更新后才报错。Claude 的 semver 依赖约束是可复用先例。[Claude plugin dependencies](https://code.claude.com/docs/en/plugin-dependencies)

### 8.3 真正可用的回滚

**来源事实。** Claude 会把旧 plugin 版本缓存约 14 天，但公开文档没有把它描述为面向用户的 downgrade/rollback 命令，不能把“有缓存”误报成“已有回滚”。[Claude plugin caching](https://code.claude.com/docs/en/plugins-reference#plugin-caching-and-file-resolution)

**综合推断。** 每次激活前保留 `previous` 与 `lastKnownGood`：

- 内容目录不可变，激活只是原子切换 `current` 指针。
- parse/load/adapter 部署失败自动回滚。
- 用户可在 Recent updates 中一键回滚。
- 回滚同时 quarantine 失败 digest，直到用户显式重试或发布新 digest。
- 若 Skill 写入了外部数据，release manifest 应声明数据迁移和 `rollbackSafe`；否则只回滚 Skill 文件可能不安全。

## 9. 反模式

1. **每次检查都弹窗。** 会把高频发布直接变成通知疲劳。
2. **只比较 semver。** 发布者可复用版本号，Git 分支会移动；必须锁不可变摘要。
3. **把 checksum 当成信任。** 它只能证明内容一致，不能证明来源善意。
4. **把“只改提示词”视为无风险。** 指令变化可能引入 prompt injection、数据外传或行为漂移。
5. **对所有第三方源默认自动更新。** 与 Claude、Copilot、VS Code Agent Plugins 的信任分层经验相反。
6. **更新当前活跃会话。** 同一任务内出现两套 Skill 规则，难以审计和复现。
7. **一个 Agent 一套提醒。** 同一 Skill 被六个宿主重复提醒，是跨 Agent 用户最明显的噪声来源。
8. **静默覆盖本地修改。** 破坏用户定制，且无法判断新版本失败还是本地 patch 失败。
9. **失败后继续反复尝试并反复提醒。** 应 quarantine 失败 digest，并对事件去重。
10. **把缓存宣传成回滚。** 没有原子切换、状态恢复、入口和审计的缓存不等于可用回滚。
11. **只写 changelog，不展示能力 diff。** 用户真正需要知道的是新增脚本、工具、网络、secret、MCP 和来源变化。
12. **由管理器绕过宿主安全确认。** Adapter 必须保留 Claude 高风险来源同意、Gemini 企业策略、VS Code 外部命令确认等原生边界。
