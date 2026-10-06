---
title: "Skill 内置可选更新提醒器：技术设计提案: 7. 运行流程"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-10-06
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案: 7. 运行流程."
relates_to: ["archify-docs-skill-embedded-optional-update-notifier-design", "archify-docs-skill-embedded-optional-update-notifier-design-3"]
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-10-06 · Task: Use Skill 内置可选更新提醒器：技术设计提案: 7. 运行流程.

## 7. 运行流程

```mermaid
flowchart TD
    A[Skill 被激活] --> D[首个候选产物存在后运行 check-update.mjs]
    D --> E
    E --> F{nextCheckAt 尚未到期?}
    F -->|是| G[返回 silent]
    F -->|否| H[无条件 GET stable.json]
    H --> I{请求与校验成功?}
    I -->|否| J[记录退避时间并返回 silent]
    I -->|是| K{候选 SemVer 是否严格高于安装版本?}
    K -->|否| L[刷新缓存并返回 silent/current]
    K -->|是| M{候选 digest 是否已确认展示?}
    M -->|是| N[按提醒策略返回 silent]
    M -->|否| O[返回 update_available + eventKey]
    O --> P[Agent 展示提醒]
    P --> Q[确认 eventKey 已展示]
    Q --> R[继续原始任务]
    G --> R
    J --> R
    L --> R
    N --> R
```

### 7.1 检查步骤

1. 读取随包发布的 `skill-release.json`，确认本地 `skillId`、channel、版本、官方仓库和固定 manifest URL；完成条件是得到合法的本地身份，或安全地返回 `silent`。
2. 读取用户缓存并检查 `nextCheckAt`；完成条件是直接使用未过期缓存，或进入一次远端检查。
3. 使用硬编码可信 origin 无条件请求 `stable.json`；不持久化或回传服务端 validator。完成条件是在总超时内获得 `200` 或静默失败结果。
4. 校验响应大小、JSON schema、`skillId`、channel、来源和必要字段；完成条件是候选身份可被本地确定地接受或拒绝。
5. 先比较候选与本地版本的 SemVer precedence；只有严格更高的稳定版本才是更新。随后用不可变 digest 构造事件身份并检查是否已经展示；完成条件是输出一个机器可判定状态。同版本或降级候选即使 digest 不同也必须返回 `current`。
6. Agent 只在 `update_available` 时展示提醒，然后确认该 `eventKey` 已展示；完成条件是提醒状态与实际用户可见行为一致。
7. Agent 继续用户原始任务；完成条件是版本检查不会取代或缩减原请求。

## 8. 本地发布快照

`skill-release.json` 随每个版本构建，不由运行时修改：

```json
{
  "schemaVersion": 1,
  "skillId": "archify",
  "channel": "stable",
  "version": "3.1.0",
  "source": {
    "repository": "https://github.com/tt-a1i/archify"
  },
  "updateManifestUrl": "https://tt-a1i.github.io/archify/skill-updates/archify/stable.json"
}
```

本地快照使用严格字段白名单，并由 release identity 门禁保证与 `package.json` 完整版本一致。运行时只接受不超过 4 KiB 的非符号链接普通文件，并通过固定文件句柄执行有界读取；路径到句柄绑定期间发现替换即拒绝，绑定完成后只从该固定 inode 读取。FIFO、设备文件、符号链接和超限内容都按无效安装静默处理，不会阻塞 Skill 主流程。候选的 tree/archive digest 只存在于外部稳定版 manifest：把当前 ZIP 的 digest 写进 ZIP 内部会形成无法收敛的自引用。运行时永远不会用远端声明重写本地身份。

## 9. 远端发布协议

`stable.json` 示例：

```json
{
  "schemaVersion": 1,
  "skillId": "archify",
  "channel": "stable",
  "version": "3.2.0",
  "publishedAt": "2026-08-28T08:00:00Z",
  "source": {
    "repository": "https://github.com/tt-a1i/archify",
    "ref": "v3.2.0",
    "treeSha": "8f11d3..."
  },
  "artifact": {
    "sha256": "56da..."
  },
  "summary": "改进大型项目扫描与架构图布局",
  "releaseNotes": "https://github.com/tt-a1i/archify/releases/tag/v3.2.0",
  "severity": "normal"
}
```

### 9.1 字段约束

| 字段 | 要求 |
|---|---|
| `schemaVersion` | 必须为检查器支持的整数版本 |
| `skillId` | 必须与本地快照完全一致 |
| `channel` | v0.1 仅接受 `stable` |
| `version` | 必须是严格的稳定 SemVer `MAJOR.MINOR.PATCH`；不接受 prerelease、build metadata 或数字前导零 |
| `publishedAt` | 必须是秒精度、真实日历日期的 UTC `YYYY-MM-DDTHH:mm:ssZ`；v0.1 以稳定版 annotated tag 的 tagger time 为权威值，运行时不把它用于调度或事件身份 |
| `source.repository` | 必须匹配本地允许的官方仓库 |
| `source.ref` | 必须精确等于 `v<version>`；只能验证，不能拼接成 shell 命令 |
| `source.treeSha` | 必须是发布 tag 中 `archify/` 的 40 位小写 Git tree SHA |
| `artifact.sha256` | 必须是发布 `archify.zip` 的 64 位小写 SHA-256；用于提醒事件身份 |
| `summary` | 必填纯文本，1–160 个字符；v0.1 校验但不直接输出远端文本 |
| `releaseNotes` | 必须逐字节等于 `https://github.com/tt-a1i/archify/releases/tag/v<version>`，不接受显式端口、大小写变体、查询或片段 |
| `severity` | `normal` 或 `security`；两者都不触发自动安装 |

响应体硬上限为 32 KiB，重定向禁用。非成功响应、错误媒体类型和声明超限的响应会先取消未读 body，再静默失败。
