---
title: "Skill 内置可选更新提醒器：技术设计提案: 10. 本地缓存协议"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案: 10. 本地缓存协议."
relates_to:
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-2.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-4.md
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Skill 内置可选更新提醒器：技术设计提案: 10. 本地缓存协议.

## 10. 本地缓存协议

某个完整 committed-<generation>/state.json 示例：

```json
{
  "schemaVersion": 1,
  "skillId": "archify",
  "installedVersion": "3.1.0",
  "check": {
    "nextCheckAt": "2026-08-31T08:00:00Z",
    "consecutiveFailures": 0
  },
  "notification": {
    "offeredDigests": [
      "sha256:56da..."
    ],
    "acknowledgedDigests": [
      "sha256:12ab..."
    ]
  },
  "candidate": {
    "version": "3.2.0",
    "targetDigest": "sha256:56da...",
    "severity": "normal",
    "releaseNotes": "https://github.com/tt-a1i/archify/releases/tag/v3.2.0"
  }
}
```

缓存状态载荷只持久化调度、去重和展示候选所需的最小事实。eventKey 始终由 skillId 与 targetDigest 确定推导；远端 publishedAt 在网络边界校验后不进入缓存。未被行为读取的观测时间不成为持久协议字段。每个 state.json 只接受不超过 64 KiB 的非符号链接普通文件，需要解析的 active-claim/owner.json 只接受不超过 1 KiB 的非符号链接普通文件；读取器使用 O_NOFOLLOW、O_NONBLOCK，并在读取前完成路径 → 句柄 → 路径的身份绑定，随后最多从固定 inode 读取“上限 + 1”字节。pending-*/owner.json 不解析内容，只要求它是非符号链接普通文件，并把 mtime 当作 lease marker。缓存叶文件还必须位于读取前后身份不变的真实 committed、pending 或 active-claim 父目录中；嵌套父目录替换不能借叶文件检查绕过。绑定期间发现替换、特殊文件、链接或超限文件时，该记录被跳过或使本轮缓存失败关闭；绑定后的路径改名不改变本次固定句柄读取，因此恶意 FIFO 不能让检查器永久阻塞。

缓存目录准备也属于协议边界。检查器先把位于用户主目录或系统临时目录下的受信任前缀解析成真实路径，再从文件系统根开始逐级 lstat；已有组件必须是真实目录，缺失组件只按单层创建，符号链接和其他文件类型一律拒绝。创建完成后使用 BigInt 设备号/inode（零 inode 且 birthtimeNs 可用时回退到 birthtime 与文件模式；两者都不可用时失败关闭）重验全部组件，并把已经验证的规范路径和祖先快照作为本次进程的缓存 token。缓存读取和每次 mkdir、独占写入、改名、非递归清理都在操作前后复验同一 token；独占写入固定新建文件句柄，并把句柄的 BigInt inode 与预期字节数绑定到路径后置检查，创建或改名也必须验证原缓存路径中的预期对象及其类型。operation/claim 状态转换只接受真实目录，临时 state 转换只接受普通文件；仅损坏 active claim 的退役路径显式允许文件或符号链接。发现身份变化、结果缺失或类型错误时返回 silent/cache-unavailable，不发起后续网络请求，也不把提醒或确认报告为成功。未成功晋升的预填充 claim 只原子改名为唯一的 discarded-claim，不递归删除目录。

写入端使用紧凑 JSON，并在提交前执行同一个 64 KiB 硬门禁。除了待提交快照本身必须可读，还要按顺序模拟全部 offeredDigest 的确认闭包，验证每个中间态和最终态均可提交；每个状态还要为“保留 last-good candidate 的失败刷新”预留最长 ISO 时间戳所需空间。只有 offered 状态已经原子持久化、全部后续确认可落盘且失败退避可提交时，检查器才允许返回 update_available。确认历史保持精确且不剪枝。极端情况下，若加入新候选会超过容量，检查器不会展示一个无法确认的提醒，而是保留全部 offered/acknowledged 历史、撤销旧 candidate、提交失败退避并返回 silent/cache-unavailable；已有 offered 事件仍可晚到确认。

## 10. 本地缓存协议 (cont. 1)

缓存根目录下面按本地完整版本的 SHA-256 前缀分片。未过期缓存直接读取最高完整、合法的 committed generation，不创建协调记录。需要写入时，检查器先以原子 mkdir 创建永久的 reserved-<generation> 分配标记，再只写自己的 pending-<generation> 目录；reservation 从不改名、删除或复用。generation 只接受最多 20 位十进制文本，分配器从全部合法操作目录中选择最小未占用编号；超长或非规范伪名称不参与分配，不能借稀疏高水位制造超长文件名并永久阻断检查。

v0.1 把协调目录视为追加式本地 journal：reserved、完整 committed、fenced、cancelled、retired-claim 和 discarded-claim 均保留，避免在并发路径中引入递归清理或 generation 复用。正常完成路径会转换 pending 和预填充 claim；最后一个成功 writer 的 active-claim 会保留到下一位 writer 退役，进程在 claim 晋升前崩溃也可能留下长期 orphan claim-*。这些残留同样计入 journal 增长。代价是同一版本分片的 inode 数和 readdir 成本会随写入次数增长。v0.1 不在运行路径内压缩 journal；回收依赖操作系统缓存清理、用户删除整个版本分片，或后续提供经过身份校验的整体压缩协议。升级产生的新版本分片天然与旧 journal 隔离。

generation 只负责提交顺序，固定的 active-claim 负责网络请求互斥。候选 writer 先在自己的预填充 claim 目录写入 generation 与随机 token；每轮先检查固定 claim，只有路径不存在时才通过原子 rename 晋升，绝不直接覆盖一个空目录。晋升成功后还必须确认自己的 pending lease 仍新鲜，并在最终缓存 token 复验之后、调用 fetch 前再次确认 active generation/token；任何一个可观测等待点失权都取消而不发请求。即使两个进程都读到“没有 pending”的旧快照，在 lease 有效的协作竞态中也只有一个能进入 fetch，失败者取消自己的 pending。完成者不删除固定 claim；下一位只在看到对应 terminal generation 或 30 秒硬 lease 过期时，才把它原子移动到按旧实例稳定身份命名的退役目录。移动前写入不可覆盖的 retirement guard；损坏 claim 的 retirement key 不包含会被 guard 合法改变的 ctime，且 rename 仍绑定检查时的对象身份，因此延迟退休者不能搬走后继 claim。退役目标必须经 lstat 确认为分片内的真实非符号链接目录；异常目标只会静默拒绝，绝不沿嵌套链接把 claim 移出缓存分区。退役目标确定且保留，因此落后竞争者不能把新 owner 的 claim 当作旧空目录移走。旧 owner 也从不触碰后继 claim，所以即使 PID 已复用或进程在 lease 后恢复，也只能被更高 generation fencing，不能发布旧状态。普通文件、符号链接、缺失或错误类型的 owner.json 等损坏 claim 在 lease 内按 busy 处理，超时后按稳定实例身份退役；重复的相同坏内容不会撞上旧 retirement 路径而永久阻塞。
