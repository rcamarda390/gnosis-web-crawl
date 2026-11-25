---
title: "Skill 内置可选更新提醒器：技术设计提案: 10. 本地缓存协议 (cont. 2)"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案: 10. 本地缓存协议 (cont. 2)."
relates_to:
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-3.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-5.md
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Skill 内置可选更新提醒器：技术设计提案: 10. 本地缓存协议 (cont. 2).

## 10. 本地缓存协议 (cont. 2)

提交不是“读 token 后覆盖固定文件”。writer 在 mutation 前后验证自己仍持有同一 active generation/token；更高 generation 接管后，会把所有较低 pending 逐个原子改名为唯一的 fenced 目录，再重新读取最高 committed 快照、应用本次 mutation、写完自己的完整 state，最后把自身 pending 原子改名为 committed。尚未取得 claim 的低 generation 在 promote 的每一轮都重新检查更高 reservation；一旦被超越或看到 active owner 的 generation 更高就必须放弃，不能退役已经完成的高代 claim 并让 active generation 回退。因此它暂停在 reservation、pending、claim 晋升、晋升后重读状态或最终 token 复验等可观测窗口时，恢复后不会在高代之后发起第二次 GET，也不能补交一份 reader 会忽略的旧提交。低 generation 若已先提交，高 generation 必然读到并继承它；若 fencing 先完成，旧 owner 的原路径永久消失，后续写入或提交只能失败，不能覆盖新状态。reader 永远忽略 reserved、pending、fenced、cancelled、claim、临时文件和不完整 committed。generation 标记不回退或复用；缓存或协调记录损坏时回退到上一条合法 committed，不影响 Skill 主流程。

## 10.1 offered 与 acknowledged

检查器输出提醒并不等于用户已经看见。为了避免 Agent 未展示结果却把版本永久标记为已提醒，采用两阶段状态：

1. check 返回 update_available 和 eventKey，把 digest 加入尚待确认的 offeredDigests。
2. Agent 展示提醒后执行轻量本地确认，把该事件从 offeredDigests 移入 acknowledgedDigests。

确认调用只写缓存，不联网。它仅在真正出现新候选时增加一次工具调用。
确认按 eventKey 中的 digest 匹配已 offered 集合，而不要求它仍是当前候选；因此刷新从 A 切到 B 时，刷新期间已经展示的 A 仍可可靠确认。确认集合在当前安装版本的缓存分片内持久保留，所以 stable manifest 即使经历 A → B → A 回退，已确认的 A 也不会再次提醒。

acknowledgedDigests 不采用概率结构或有损淘汰；这样不会因容量治理而重新提醒已经确认的事件。单一安装版本在积累到 64 KiB 极限后会进入静默退避，不再接纳新提醒，直至该版本分片被替换或清理。这是 v0.1 用“永不返回不可确认提醒”换取精确去重的显式边界。

如果评审认为第二次调用成本高于“偶尔漏提醒”的风险，可在 MVP 中合并 offered/acknowledged，但需要把该取舍记录为已知限制。

## 11. 检查器输出协议

检查器 stdout 只输出一行 JSON；诊断日志写入受控 debug 日志或 stderr，并且默认关闭。

### 11.1 静默

```json
{"status":"silent","reason":"cache-valid"}
```

可用 reason：

- cache-valid
- current
- already-notified
- runtime-unavailable
- check-failed
- invalid-manifest
- invalid-local-release
- cache-unavailable
- check-in-progress
- disabled
- invalid-clock
- invalid-acknowledgement
- invalid-arguments

所有 silent 状态对用户表现一致，Agent 不输出“当前已是最新版”或内部错误。

### 11.2 有可选更新

```json
{
  "status": "update_available",
  "eventKey": "archify@sha256:56da...",
  "installedVersion": "3.1.0",
  "latestVersion": "3.2.0",
  "targetDigest": "sha256:56da...",
  "severity": "normal",
  "summary": "Archify 3.2.0 is available; see the official release notes for details.",
  "releaseNotes": "https://github.com/tt-a1i/archify/releases/tag/v3.2.0"
}
```

summary 由已安装检查器根据已校验版本号生成固定文案，不透传远端 summary。manifest 仍保留供发布审核使用的简短摘要，但不能借提醒通道向 Agent 注入动态指令。

### 11.3 展示确认

Agent 只在提醒已经对用户可见后运行 --ack "<eventKey>"。成功 stdout 为：

```json
{"status":"acknowledged","eventKey":"archify@sha256:56da..."}
```

无效、过期或竞争失败的确认使用上面的 silent 协议，不联网，也不改变安装内容。

### 11.4 安全更新

安全更新使用相同协议，仅将 severity 设为 security。它可以使用更醒目的文案，但在 v0.1 中仍由用户决定是否更新。

## 12. 检查策略

建议默认值：

| 参数 | 默认值 |
|---|---:|
| 正常检查 TTL | 72 小时 |
| 随机 jitter | ±20% |
| HTTP 总超时 | 1000 毫秒 |
| 单次检查重试 | 0 |
| 响应体上限 | 32 KiB |
| 更新通道 | stable |
| 同一 digest 主提醒 | 1 次 |
| 已确认 digest 再次提醒 | 不提醒 |

失败时不在当前调用内重试。当前实现第一次失败后退避 6 小时，连续失败后退避 24 小时。失败状态不能被解释成“当前已经是最新版”。新候选导致状态容量超限时使用同一退避节奏，并删除已经被成功刷新撤回的旧 candidate，防止退避期间重复展示旧候选。

只有失败刷新保留 last-good candidate。一次成功且通过全部契约校验的刷新以当前 manifest 为权威；如果维护者撤回先前较高版本并把 stable manifest 恢复为当前版或更低版，检查器必须提交该结果并返回 current，不能继续展示已撤回候选。

每次 TTL 到期后执行一次无条件 GET。v0.1 不持久化或回传 ETag 等不透明服务端 validator，避免把每客户端唯一值变成长生命周期关联标识；304 因此一律按普通 HTTP 失败处理。刷新进程持有新鲜 pending 时，其他检查只读已经原子提交并成功 offered 的 last-good 候选；展示确认会按不受系统时间回拨影响的单调时钟在 1.2 秒内有界等待，若自己的 generation 被更高 writer fence 则重新分配并重试，避免用户已经看到提醒却丢失 ack。
