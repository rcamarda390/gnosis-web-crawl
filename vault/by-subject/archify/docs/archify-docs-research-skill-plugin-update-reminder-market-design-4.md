---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 3.7 `check`、`preview`、`apply` 必须是不同操作"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 3.7 `check`、`preview`、`apply` 必须是不同操作."
relates_to: ["archify-docs-research-skill-plugin-update-reminder-market-design", "archify-docs-research-skill-plugin-update-reminder-market-design-3", "archify-docs-research-skill-plugin-update-reminder-market-design-5"]
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 3.7 `check`、`preview`、`apply` 必须是不同操作.

## 3.7 `check`、`preview`、`apply` 必须是不同操作

**来源事实。** `gh skill preview` 可以不安装就查看 Skill 文件和内容，`gh skill update --dry-run` 只报告候选，交互更新先列出再确认。相反，Vercel Labs `skills` 当前源码把 `check`、`update`、`upgrade` 都路由到同一 `runUpdate`，发现变化后会重新安装，只有上游删除另行确认。[`gh skill preview`](https://cli.github.com/manual/gh_skill_preview)、[`gh skill update`](https://cli.github.com/manual/gh_skill_update)、[Vercel CLI routing](https://github.com/vercel-labs/skills/blob/main/src/cli.ts)、[Vercel update implementation](https://github.com/vercel-labs/skills/blob/main/src/update.ts)

**综合推断。** 更新控制面的 API 和 UI 必须严格区分：

- `check`：只取元数据、解析 candidate，不写宿主目录。
- `preview/diff`：可下载到隔离缓存，但不激活。
- `stage`：验证后准备不可变内容。
- `apply/activate`：明确改变宿主状态。

任何名为 check/dry-run 的入口都不能产生安装副作用，这是自动提醒服务可被用户信任的前提。

## 4. 推荐架构：一个控制面，多个 Agent Adapter

```text
Registries / Git / Archives / Local sources
                    │
          Resolver + Provenance verifier
                    │
       Candidate diff + Risk classifier
                    │
     Policy engine + Reminder scheduler
                    │
      Content-addressed staging store
                    │
    ┌────────┬────────┬────────┬────────┐
  Codex    Claude   Copilot   Gemini  Cursor/OpenCode
 adapter   adapter   adapter   adapter      adapters
    └────────┴────────┴────────┴────────┘
                    │
        Activation / health / rollback log
```

**综合推断。** 同一个 canonical Skill 被多个 Agent 使用时，只生成一个候选、一次安全评估、一个提醒事件；adapter 只负责宿主路径、manifest 转换、reload/restart 和原生命令调用。内容保存在 content-addressed store，宿主目录使用原子复制或链接到当前版本，避免六份内容漂移。

## 4.1 三类数据必须分开

1. **Publisher release（发布者声明，不可变）**：版本、来源、摘要、通道、兼容性、权限、依赖、变更说明、签名。
2. **Installation lock（解析结果，不可变历史）**：最终 commit/tree/content SHA、安装时间、adapter 目标、previous/LKG。
3. **User policy & reminder state（用户本地可变）**：Auto/Prompt/Manual、pin、snooze、skip-version、已批准权限、上次提醒时间。

不要把 `snoozed_until` 写进发布者 manifest，也不要让发布者覆盖用户已批准权限。

## 4.2 推荐统一 release manifest

为保持 Agent Skills 兼容，继续把 `SKILL.md` 作为运行时入口；新增 sidecar `skill-release.json`，或由 registry 在服务端提供同构记录。Agent Skills 的 `metadata` 仅是字符串映射，不适合承载复杂权限和宿主矩阵。[Agent Skills Specification](https://agentskills.io/specification) Agent Plugins 的 `$schema` 已证明“宿主不支持 schema 就拒绝”是一条可机器执行的格式兼容边界，但其 update 生命周期仍由客户端管理；本方案沿用 schema gate，再补 host capability matrix。[Agent Plugins Specification](https://agent-plugins.org/specification)

```json
{
  "schema": "skill-release/v1",
  "id": "com.example/pdf-review",
  "name": "pdf-review",
  "version": "2.3.1",
  "channel": "stable",
  "publisher": { "id": "example", "keyId": "sigstore:key-123" },
  "source": {
    "type": "git",
    "url": "https://github.com/example/skills",
    "ref": "v2.3.1",
    "subdir": "skills/pdf-review"
  },
  "resolved": {
    "commitSha": "...",
    "treeSha": "...",
    "contentSha256": "..."
  },
  "compatibility": {
    "manager": ">=1.2.0",
    "agents": {
      "codex": ">=2026.8",
      "claude-code": ">=2.1",
      "copilot-cli": "*",
      "gemini-cli": ">=0.8",
      "cursor": "*",
      "opencode": "*"
    },
    "os": ["darwin", "linux", "win32"]
  },
  "components": {
    "instructions": true,
    "scripts": ["scripts/extract.py"],
    "hooks": [],
    "mcpServers": []
  },
  "permissions": {
    "tools": ["shell:python"],
    "filesystem": ["read:user-selected"],
    "network": ["api.example.com:443"],
    "secrets": [],
    "commands": ["python scripts/extract.py"]
  },
  "dependencies": { "skills": { "base-review": "^1.4" } },
  "release": {
    "publishedAt": "2026-08-28T00:00:00Z",
    "severity": "normal",
    "breaking": false,
    "notesUrl": "https://example.com/releases/2.3.1"
  },
  "signatures": [{ "type": "sigstore", "bundle": "..." }]
}
```

manifest 必须通过 canonical JSON 计算摘要；`resolved` 字段由 resolver 锁定后写入 lock，不能盲信远端自报。结构化 permissions 是更新评审用的“能力意图”，不替代宿主运行时 sandbox/approval。
