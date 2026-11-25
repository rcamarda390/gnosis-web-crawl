---
title: "Skill 内置可选更新提醒器：技术设计提案: 16. 失败处理"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案: 16. 失败处理."
relates_to:
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-5.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-7.md
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Skill 内置可选更新提醒器：技术设计提案: 16. 失败处理.

## 16. 失败处理

| 故障 | 行为 | 下次检查 |
|---|---|---|
| DNS、离线、超时 | silent/check-failed | 6 小时后 |
| HTTP 304 | silent/check-failed；无条件请求不接受 304 | 退避 |
| HTTP 4xx/5xx | silent/check-failed | 退避 |
| 响应超过上限 | silent/invalid-manifest | 首次 6 小时，连续失败 24 小时 |
| JSON/schema 错误 | silent/invalid-manifest | 首次 6 小时，连续失败 24 小时 |
| skillId/仓库不匹配 | silent/invalid-manifest | 首次 6 小时，连续失败 24 小时 |
| 验证时缓存根或任一祖先是符号链接/非目录，或关键 mutation 前后身份变化/后置条件不成立 | silent/cache-unavailable；停止后续联网且不报告提醒/确认成功 | 下次激活重新验证 |
| state.json 或需解析的 active-claim/owner.json 是 FIFO、符号链接、非普通文件、超限或内容损坏 | 不跟随该叶文件；回退合法 generation，或按 claim lease 恢复 | 正常 TTL |
| pending-*/owner.json 缺失、是链接或非普通文件 | 不读取内容并把该 pending 视为无有效 lease；更高 generation 可 fencing | 正常 TTL |
| 合法 operation 名称对应的目录被替换成符号链接或非目录 | silent/cache-unavailable；不能把活跃 writer 当成不存在 | 下次激活重新验证 |
| 新候选使提交、顺序确认闭包或失败退避投影超过 64 KiB | 不返回提醒；保留精确历史、撤销旧候选并 silent/cache-unavailable | 首次 6 小时，连续失败 24 小时 |
| 本地发布快照是 FIFO、符号链接、非普通文件、超限或内容损坏 | silent/invalid-local-release，不联网 | 修复安装后 |
| Node.js 不可用 | 跳过检测 | 下次激活 |
| 并发检查 | 新鲜 lease 内一个进程检查，其余使用缓存；跨越 lease 的进程暂停可能产生重复幂等 GET，但只有当前 generation 可提交 | 正常 TTL |
| 系统时间回拨 | 对异常时间戳设上限并重新计算 | 正常 TTL |

无论哪种故障，都不能改变主任务结果或安装内容。

## 17.1 单元测试

- TTL 未到期时不发起网络请求。
- 响应中的不透明 validator 不持久化、不回传，304 一律失败静默。
- 同版本或降级候选无论 digest 是否变化都返回 current。
- 成功刷新可以撤回先前较高候选；失败刷新保留 last-good 候选。
- 严格更高的稳定 SemVer 返回 update_available；digest 只负责事件身份和展示确认去重。
- 已确认展示的 digest 按策略静默。
- timeout、无效 JSON、超大响应、字段缺失均返回 silent。
- skillId、channel、repository 不匹配时拒绝候选。
- summary 和 URL 不会进入命令执行路径。
- 只有完整 committed generation 可读，并发调用不会发布半写 JSON。
- 刷新持有新鲜 pending 时其他检查只读 last-good offered 候选，展示确认有界等待或被 fence 后重试并持久化。
- 过期 lease 即使记录了存活或复用的 PID 也可被高 generation 接管；恢复的旧 owner 无 pending 路径可提交，也不会删除新 owner 的唯一目录。
- allocation 暂停在扫描后或 reservation 后时，generation 仍不复用；任何已被更高 reservation 超越的低代提交都会失败并按确认预算重试。
- 两个调用即使都拿到空 precheck 快照，在新鲜 lease 的协作竞态中也只有 active-claim winner 可以发出网络请求；stale 空 claim 的并发接管不能覆盖或偷走新 owner。
- 晋升后已过期的 contender、持有旧 supersession 快照的低代，以及在重读状态或最终 token 复验时失权的 owner 都不得发出第二次 GET 或退役更高代 active claim；跨 lease 暂停可能重复幂等 GET，但旧 owner 仍不能提交。
- 超过 20 位的伪 generation 不影响分配；伪造的 retirement 文件或符号链接不能让 rename 写出版本缓存分区。
- 文件、符号链接、空目录和错误 owner.json 等 claim 损坏在 30 秒 lease 后都可恢复；重复坏内容使用不同实例身份退役。
- 刷新期间展示的 last-good digest 即使随后被新候选替换，仍可确认；A → B → A 回退不会再次展示已确认的 A。
- 不同已安装版本使用独立状态分片，不会互相清除 ack。
- 合法 JSON 但候选缓存语义损坏时拒绝整个 generation，回退上一条合法 committed 或执行一次无条件重建。
- 本地发布快照和 state.json 遇到 FIFO、指向 FIFO 的符号链接或超限普通文件时，在看门狗时限内静默返回或恢复，绝不永久阻塞；active owner 的异常类型按 claim lease 恢复，pending owner 只作为 mtime marker 而不读取内容。
- 验证时可见的缓存根/嵌套祖先符号链接、准备期替换、缓存读取期替换、关键 mutation 前后的祖先替换和替换—恢复 ABA 都会失败关闭；系统调用间的同权限精确竞态可能影响替代树中一个镜像命名路径，但不存在递归清理，不会触发后续联网，也不会把提醒或确认返回为成功。
- 恰好 64 KiB 且具备恢复余量的 offered 状态仍可确认，64 KiB + 1 字节的状态被忽略；多个 offered 的顺序确认闭包和 nextCheckAt: null 的最坏失败退避均覆盖容量边界，新候选容量不足时不剪枝确认历史。

## 17.2 集成测试

- Codex、Claude Code、Cursor、OpenCode 至少各验证一次激活流程。
- 有更新时，提醒出现后原任务继续完成。
- 没有更新时，用户看不到任何版本检查文案。
- 断网条件下，端到端额外等待不超过配置的总超时。
- Agent 未展示提醒时，候选不会被错误永久标记为已读。
- debug 日志不包含项目路径、用户输入和响应正文之外的敏感数据。

## 17.3 安全不变量测试

- 检查器不引用 shell 或进程执行 API。
- 远端字段和验证时可见的符号链接不能把检查器写入导向 Skill 根目录、项目目录或 Agent 配置目录；同权限系统调用间竞态按 15.3 的残余边界处理。
- 任意远端 manifest 都不能改变请求 origin、缓存路径或本地命令。
- 恢复性错误统一退出成功并返回有效的 silent JSON。

## 18. 验收标准

v0.1 达到以下条件后可进入小范围发布：

- 100% 更新检查仅执行只读网络请求和本地缓存写入。
- 0 条代码路径可以下载、安装或执行候选版本内容。
- 缓存命中时脚本执行时间目标低于 50 毫秒，不计 Agent 工具调用调度。
- 网络检查的额外等待由 1000 毫秒总超时严格封顶。
- 同一个候选 digest 成功确认后不再提醒；正常路径展示一次，展示与确认间故障允许重复。
- 所有恢复性故障均不阻断用户任务。
- 用户未明确选择后续动作时，Skill 安装状态完全不变。
- 提醒内容包含当前版本、候选版本、摘要和官方发布说明。
- 至少在四个目标 Agent 中完成真实调用验收。
