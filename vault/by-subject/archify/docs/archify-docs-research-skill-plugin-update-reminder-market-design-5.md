---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 4.3 推荐 lock 与提醒状态"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 4.3 推荐 lock 与提醒状态."
relates_to: ["archify-docs-research-skill-plugin-update-reminder-market-design", "archify-docs-research-skill-plugin-update-reminder-market-design-4", "archify-docs-research-skill-plugin-update-reminder-market-design-6"]
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 4.3 推荐 lock 与提醒状态.

## 4.3 推荐 lock 与提醒状态

```json
{
  "skillId": "com.example/pdf-review",
  "installed": {
    "version": "2.3.0",
    "contentSha256": "old...",
    "sourceIdentity": "git:https://github.com/example/skills#skills/pdf-review",
    "activatedAt": "2026-08-01T09:00:00Z"
  },
  "candidate": {
    "version": "2.3.1",
    "contentSha256": "new...",
    "risk": "R1",
    "compatibility": "pass",
    "permissionDiff": { "added": [], "removed": [] }
  },
  "policy": {
    "mode": "prompt",
    "channel": "stable",
    "constraint": "^2.3",
    "pin": null
  },
  "reminder": {
    "eventKey": "com.example/pdf-review@new...",
    "lastNotifiedAt": null,
    "snoozedUntil": null,
    "skippedCandidate": null
  },
  "activation": {
    "previousContentSha256": "older...",
    "lastKnownGoodContentSha256": "old...",
    "targets": ["codex", "claude-code", "cursor"]
  }
}
```

`eventKey = skill_id + target_digest` 是去重核心：同一候选无论检查多少次都只累计一条 inbox 事件；新 digest 到来会自动解除旧版本的 skip，但不会解除 pin。

## 4.4 状态机

```mermaid
stateDiagram-v2
    [*] --> Discovered
    Discovered --> Verified: resolve source + digest/signature
    Discovered --> Rejected: provenance/integrity failed
    Verified --> Incompatible: adapter/OS/dependency failed
    Verified --> NeedsReview: trust or capability expanded
    Verified --> Eligible: policy allows
    NeedsReview --> Eligible: user/org approves exact diff
    NeedsReview --> Skipped: skip candidate
    Eligible --> Staged
    Staged --> PendingActivation
    PendingActivation --> Active: reload/restart/next session
    Active --> Healthy
    Active --> RolledBack: load/health/user failure
    RolledBack --> Quarantined
    Healthy --> [*]
```

每个状态变化写入审计日志；`Rejected`、`Incompatible`、`Quarantined` 不能被普通自动更新策略绕过。

## 5. 风险分级与默认动作

| 等级 | 典型条件 | 默认更新动作 | 默认提醒 |
|---|---|---|---|
| R0 可信低风险 | 官方/已验证发布者；签名与 digest 有效；同源同通道；无权限、脚本、hook、MCP、依赖或兼容变化；用户已 opt-in 自动更新 | 24 小时冷静期后 staged，在下一会话原子激活 | 静默写入 Recent updates；周摘要可见 |
| R1 普通变化 | 指令/资产/常规功能变化；无新增特权能力；兼容通过 | Prompt 模式待用户批量更新；Auto 模式可 staged | 导航 badge + 更新收件箱；每日或每周摘要，不弹模态 |
| R2 高风险变化 | 新增/改变脚本、hooks、MCP、安装命令、网络/文件/secret 权限；换源/换发布者/换通道；兼容未知；本地副本已修改 | 阻断自动更新，要求批准精确 diff | 安静但持久的 badge；用户进入管理页时展示确认面板 |
| R3 安全事件 | 已知恶意、签名撤销、严重漏洞、来源劫持 | 立即 quarantine/禁用；有可信修复时按组织策略强制更新 | 高优先级通知，说明采取了什么动作、影响、审计与恢复入口 |

**综合推断。** 即使是 R0，也只有用户或组织事先允许该信任域自动更新时才能静默。Skill 的指令变化具有供应链风险，不建议对任意社区 Git 仓库默认自动更新。

## 6. 频繁更新时的低打扰提醒设计

### 6.1 检查 cadence

**来源事实。** VS Code Agent Plugins 提供了每 24 小时的明确行业锚点；Claude Code 使用启动后 0–10 分钟随机延迟，避免所有实例同时请求。[VS Code Agent Plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins)、[Claude 自动更新](https://code.claude.com/docs/en/discover-plugins#configure-auto-updates)

**综合推断。** 推荐默认：

- 后台：每 24 小时一次，加基于设备 ID 的确定性 ±20% jitter。
- 用户打开 Skills/Plugins 管理页：若缓存超过 15 分钟，立即刷新。
- 手动“检查更新”：立即检查，支持 dry-run。
- 网络错误：指数退避，最多 7 天；不要把失败当成“没有更新”。
- 安全撤销：独立 advisory 通道或更短 TTL，不等待普通轮询。
- 使用 ETag/If-None-Match、Git tree SHA 或 registry delta cursor，避免频繁下载完整 Skill。

### 6.2 提醒层级

1. **事件日志**：所有检查、staging、成功、失败、回滚都进入 Recent updates。
2. **导航 badge**：显示需要人处理的候选数，不显示已静默完成数。
3. **更新收件箱**：按 Skill 聚合，展示当前→目标、来源、发布者、diff、兼容、是否需 reload、回滚入口。
4. **摘要**：默认每天一次或每周一次，合并“可更新、成功、失败”。
5. **强交互**：只用于 R2 用户正主动更新时，或 R3 安全阻断；不要在 Agent 正执行任务时突然弹窗。

### 6.3 去重、延后与跳过

- 同一个 `eventKey` 最多生成一条 inbox 项；再次检查只刷新时间和严重度。
- `Snooze 1/3/7 days` 只改变下次提醒时间，不改变候选与安全状态。
- `Skip this version` 绑定不可变 target digest；新候选出现后重新提醒。
- `Pin` 绑定约束或 digest，直到用户显式 unpin；安全撤销仍可提示。
- 多 Agent adapter 失败只在同一条 Skill 事件里展开为 target 子状态，不生成六条通知。

**证据边界。** Pin/dry-run 在 `gh skill` 中有官方实现；“Snooze”和“Skip this version”在本次查阅的主流 Agent Skills 官方机制中未形成共同标准，属于本方案为高频更新补齐的产品能力。

### 6.4 一条合格的提醒至少显示

- `pdf-review 2.3.0 → 2.3.1`，以及 immutable target digest。
- 来源与发布者是否变化、签名/完整性状态。
- 变更摘要，并把 `SKILL.md` 指令、scripts、hooks、MCP、依赖分栏。
- 权限 diff：新增、收窄、移除。
- 各目标 Agent 的兼容状态与生效方式。
- “更新全部低风险项”“查看差异”“稍后”“跳过此版本”“固定当前版本”。
- 更新后“恢复上一版本”及其数据兼容警告。
