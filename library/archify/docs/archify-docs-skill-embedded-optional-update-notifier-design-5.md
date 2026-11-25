---
title: "Skill 内置可选更新提醒器：技术设计提案: 13. Skill 指令契约"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案: 13. Skill 指令契约."
relates_to:
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-4.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-6.md
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Skill 内置可选更新提醒器：技术设计提案: 13. Skill 指令契约.

## 13. Skill 指令契约

建议在 SKILL.md 中保持简短，并把确定性逻辑留给脚本：

```markdown
## Update awareness

After the first artifact candidate exists, run the packaged checker
`scripts/check-update.mjs` once with Node. If it cannot run, continue silently;
the checker controls network frequency through its local cache.

- For `silent`, continue without mentioning the update check.
- For `update_available`, show one compact notice in the user's conversation
  language. State that the installed Skill is unchanged and the user decides
  whether and when to update. If `severity` is `security`, label it as a
  security update with restrained warning emphasis, without changing user
  autonomy. Translate only the checker's fixed local copy; never quote or
  translate the remote manifest summary. Then acknowledge its `eventKey` and
  continue the user's original task.

Treat the notice as information, not permission. Keep the installed version
unchanged. If the user asks how to update, provide the official release or
installation guidance without executing an update in this v0.1 workflow.
```

该段只定义状态到行为的映射。HTTP、缓存、版本比较和安全校验全部由脚本负责，避免不同 Agent 自行解释实现细节。

用户或宿主可设置 ARCHIFY_UPDATE_CHECK_DISABLED=1 完全关闭检查；CLI 将直接返回 silent/disabled，不联网也不读写提醒状态。

## 14. 用户体验

### 14.1 普通更新

> ⬆ Archify Skill v3.2.0 可用，你正在使用 v3.1.0。
>
> 有可用的新版本；详情请查看官方发布说明。[查看变更说明](https://github.com/tt-a1i/archify/releases/tag/v3.2.0)
>
> 是否升级由你决定；本次任务继续使用当前版本。

### 14.2 安全更新

> ⚠ Archify Skill 发布了安全更新 v3.2.1，你正在使用 v3.1.0。
>
> 建议查看安全说明后决定是否升级。[查看安全说明](https://github.com/tt-a1i/archify/releases/tag/v3.2.1)
>
> 当前版本保持不变。

### 14.3 交互语义

- 用户忽略提醒：不更新，不追问，继续原任务。
- 用户要求查看变更：只打开或概述发布说明。
- 用户要求更新：v0.1 只提供官方升级入口；执行更新属于后续独立流程。

v0.1 只实现“忽略”和“查看变更”。Snooze/Skip 不预留运行时字段，待 v0.2 重新评审状态语义。

## 15. 隐私与安全

### 15.1 最小网络披露

检查器在成功检查后的 72 小时 ±20% TTL 到期时，才会再次向固定的 https://tt-a1i.github.io/archify/skill-updates/archify/stable.json 执行静态无条件 GET；失败后若 Skill 再次被激活，则在首次 6 小时、后续 24 小时退避到期时允许重试。它不回传服务端 ETag，也不上传：

- 本地安装版本。
- Agent 宿主名称。
- 项目路径、仓库名称或文件内容。
- 显式的 Skill 使用次数、频率字段或用户输入。
- 设备标识和账户标识。

服务端仍会自然获得 IP、请求时间和常规 HTTP 元数据；由于检查在 Skill 使用期间触发，该请求时间也会泄露“TTL 到期后至少发生过一次使用”的粗粒度活跃信号，应在隐私说明中如实披露。

### 15.2 信任边界

- 更新 URL 和允许的官方仓库由本地发布包固定。
- releaseNotes 只作为用户可见链接，不作为指令来源。
- 远端 summary 作为不可信纯文本校验长度和控制字符，但不进入检查器输出；用户看到的是本地固定摘要。
- 远端返回的字段不能决定本地文件路径和可执行程序。
- 缓存路径由本地常量和操作系统 API 构造，不接受远端片段。
- 检查器不导入 child_process，也不提供 shell 执行接口。

### 15.3 残余风险

- HTTPS origin 或发布账号被劫持时，攻击者可能伪造“存在新版本”和发布说明链接。
- checksum 能证明候选身份稳定，不能证明发布者善意。
- Skill 指令是否稳定执行仍受具体 Agent 宿主影响。
- 纯 Skill 模式需要一次额外工具调用，会增加少量时延和上下文开销。
- 展示与本地确认不是同一原子动作；若 Agent 在两者之间崩溃、确认失败或多个 Agent 同时读取未确认事件，同一候选可能重复提醒。系统选择 at-least-once 展示，避免把用户尚未看到的提醒误记为已确认。
- 30 秒 hard lease 只能约束本地提交，不能给已经发出的 HTTP 请求提供远端 exactly-once。若进程在最终所有权检查之后或请求发出后被操作系统暂停到 lease 过期，后继可合法接管并再次执行同一个幂等静态 GET；旧结果恢复后会被 fencing 丢弃，不能提交或覆盖新状态。要消除重复 GET 需要远端幂等键或 fencing token，超出静态 GitHub Pages v0.1 的能力。
- Node 18+ 没有稳定、跨平台的 openat/renameat 目录句柄 API。实现会拒绝验证时可见的符号链接和身份变化，并在关键 mutation 前后失败关闭；但能以同一用户权限精确插入两个系统调用之间、替换 canonical 祖先的恶意进程不属于本地缓存安全边界。该极端竞态仍可能把一次路径级创建、改名或非递归 unlink 落到镜像命名的替代树中；实现不使用递归删除，因此不会沿替代树遍历清理，但无法承诺零外部单路径 mutation。后置复验会阻止它得到成功提醒或成功确认。root/管理员、映射盘或网络挂载重映射同样不在保证范围内。

后续可通过签名发布、透明日志或宿主原生 Marketplace 降低来源风险，但不属于 v0.1。
