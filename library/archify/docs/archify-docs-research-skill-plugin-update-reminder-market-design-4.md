---
title: "AI Agent Skills 频繁更新提醒：市场机制与统一方案: 4. 推荐架构：一个控制面，多个 Agent Adapter"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 4. 推荐架构：一个控制面，多个 Agent Adapter."
relates_to:
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design.md
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design-3.md
  - by-subject/archify/docs/archify-docs-research-skill-plugin-update-reminder-market-design-5.md
---

# AI Agent Skills 频繁更新提醒：市场机制与统一方案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/research/skill-plugin-update-reminder-market-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use AI Agent Skills 频繁更新提醒：市场机制与统一方案: 4. 推荐架构：一个控制面，多个 Agent Adapter.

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

综合推断。 同一个 canonical Skill 被多个 Agent 使用时，只生成一个候选、一次安全评估、一个提醒事件；adapter 只负责宿主路径、manifest 转换、reload/restart 和原生命令调用。内容保存在 content-addressed store，宿主目录使用原子复制或链接到当前版本，避免六份内容漂移。

## 4.1 三类数据必须分开

1. Publisher release（发布者声明，不可变）：版本、来源、摘要、通道、兼容性、权限、依赖、变更说明、签名。
2. Installation lock（解析结果，不可变历史）：最终 commit/tree/content SHA、安装时间、adapter 目标、previous/LKG。
3. User policy & reminder state（用户本地可变）：Auto/Prompt/Manual、pin、snooze、skip-version、已批准权限、上次提醒时间。

不要把 snoozed_until 写进发布者 manifest，也不要让发布者覆盖用户已批准权限。

## 4.2 推荐统一 release manifest

为保持 Agent Skills 兼容，继续把 SKILL.md 作为运行时入口；新增 sidecar skill-release.json，或由 registry 在服务端提供同构记录。Agent Skills 的 metadata 仅是字符串映射，不适合承载复杂权限和宿主矩阵。[Agent Skills Specification](https://agentskills.io/specification) Agent Plugins 的 $schema 已证明“宿主不支持 schema 就拒绝”是一条可机器执行的格式兼容边界，但其 update 生命周期仍由客户端管理；本方案沿用 schema gate，再补 host capability matrix。[Agent Plugins Specification](https://agent-plugins.org/specification)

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

manifest 必须通过 canonical JSON 计算摘要；resolved 字段由 resolver 锁定后写入 lock，不能盲信远端自报。结构化 permissions 是更新评审用的“能力意图”，不替代宿主运行时 sandbox/approval。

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

eventKey = skill_id + target_digest 是去重核心：同一候选无论检查多少次都只累计一条 inbox 事件；新 digest 到来会自动解除旧版本的 skip，但不会解除 pin。
