---
title: "Skill 内置可选更新提醒器：技术设计提案: 19. 发布与旧版本迁移"
category: docs
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md
last_reviewed: 2026-11-25
verified_against: "archify@73aaa06 (2026-10-05)"
task: "Use Skill 内置可选更新提醒器：技术设计提案: 19. 发布与旧版本迁移."
relates_to:
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design.md
  - by-subject/archify/docs/archify-docs-skill-embedded-optional-update-notifier-design-6.md
---

# Skill 内置可选更新提醒器：技术设计提案

> Source: https://github.com/tt-a1i/archify/blob/HEAD/docs/skill-embedded-optional-update-notifier-design.md · Verified against: archify@73aaa06 (2026-10-05) · Last reviewed: 2026-11-25 · Task: Use Skill 内置可选更新提醒器：技术设计提案: 19. 发布与旧版本迁移.

## 19. 发布与旧版本迁移

### 19.1 两阶段稳定版发布

本仓库原先由 main:/docs 直接发布；该模式不会等待普通 CI，因此不能承载 manifest 的发布门禁。启用本方案前，仓库管理员必须在 Settings → Pages → Build and deployment → Source 将来源一次性切换为 GitHub Actions。仓库内的 deploy-pages job 只在 main push 上运行，并显式依赖全部测试、ZIP freshness、包内 smoke 与 published-manifest 门禁；切换前不得发布新的 stable manifest。稳定版必须按以下顺序发布：

1. 发布准备提交更新包版本、Changelog 与确定性 archify.zip，但 docs/skill-updates/archify/stable.json 仍保留紧邻的上一稳定版。
2. stable tag 工作流拒绝任何已经等于或高于待发布版本的公共 manifest，然后烟测并创建带 archify.zip 资产的 GitHub Release。
3. Release 成功后，单独提交 manifest 跟进变更，填入该 tag 的 archify tree SHA、最终 Release 资产 SHA-256，以及 annotated tag 的 canonical UTC tagger time。GitHub Release published_at 只作为运营观测值，不进入 v0.1 运行时身份。
4. 后续 commit 更新 stable.json。CI 通过 GitHub API 要求 manifest 精确等于当前 latest stable Release（不是任意历史 Release），确认目标非 draft、非 prerelease，下载其中的 archify.zip，并要求它逐字节等于目标 tag 根目录提交的 archify.zip。从首个携带确定性构建器的 v2.16.0 起，CI 还会在独立 worktree 从该 tag 重建 ZIP，并再次逐字节比较；仅历史 bootstrap v2.15.0 允许以 tagged blob 作为闭环。最后再把资产 SHA-256 与 manifest、目标 tag 的 archify tree 同时核对。该门禁证明的是 manifest 部署时点的 Release 资产、tagged ZIP、确定性重建结果与 manifest 一致；如果仓库尚未启用 GitHub immutable releases，资产在部署后替换不会自动触发复验，Release 页面因而可能暴露与 manifest digest 不同的字节。v0.1 将其列为发布运营残余风险：维护者不得替换已发布资产，任何资产变更都必须使用新版本、新 tag 和新 manifest；公开启用前应优先启用并验证 immutable release。发布准备阶段可暂时保留上一版，而新 Release 建立后的下一次 main push 必须完成 manifest 跟进，不能无限期滞后。
5. 只有全部 CI job 成功，deploy-pages 才上传 docs/ artifact 并公开新候选；部署前还会确认本次 GITHUB_SHA 仍是远端 main，因此完成较晚的旧 workflow run 不能把站点回滚。PR、失败或已过时的 main push 与分支发布源都没有部署路径。

release identity 只允许公共 manifest 等于最新稳定版，或在稳定版发布准备窗口中暂时等于紧邻的上一稳定版；更旧版本不能借两阶段流程长期滞后。工作流失败时，公共 manifest 仍指向上一条完整 Release，不会提醒用户访问尚不存在的发布说明。

### 19.2 新安装用户

从引入提醒器的版本开始，发布包携带本地快照和检查脚本，后续可在再次使用 Skill 时发现候选版本。

### 19.3 旧安装用户

旧版本没有检查逻辑，无法通过本方案被远程唤醒。首次上线需要一次独立迁移活动：

- 发布 GitHub Release，并明确这是“更新提醒能力迁移版本”。
- 在 README 顶部增加阶段性升级公告。
- 置顶 Issue 或 Discussion。
- 通过已有社群、文章和发布渠道通知。
- 提供一个经过验证的官方重新安装入口。

完成这次人工迁移后，新版本用户才进入持续的内置提醒链路。

## 20. 分阶段实现

### v0.1：通知闭环

- 本地 skill-release.json。
- 远端 stable.json。
- 无依赖检查脚本。
- 72 小时 TTL、无条件 GET、1 秒超时、失败静默。
- SemVer 更新资格判断、digest 事件身份和确认后去重。
- Agent 提醒后继续原任务。
- 只提供发布说明，不执行更新。

### v0.2：用户提醒偏好

- Snooze。
- Skip this version。
- 关闭普通更新提醒但保留安全提示。
- 提醒历史和调试诊断。

### 后续独立提案

- 识别原生 Plugin/Extension 更新所有者。
- 对接 gh skill 或其他跨 Agent 更新管理器。
- 展示脚本、MCP、Hooks 和权限差异。
- 签名发布、安装验证和回滚。

这些能力不应通过扩充 v0.1 检查脚本顺带实现，应分别评审其权限与生命周期。

## 21. v0.1 已落地决策与待评审项

实现分支为便于代码评审，先采用以下可撤销决策：

1. 纯 Skill 激活增加一次本地检查器调用；网络频率由缓存限制。
2. 正常 TTL 为 72 小时，带随机 ±20% jitter。
3. 采用 offered/acknowledged 两阶段确认，只有可见提醒之后才去重。
4. 同一安装版本下，相同 ZIP digest 确认后不再提醒；不同安装版本状态分片。
5. v0.1 不实现或预留 Snooze/Skip 状态字段。
6. 运行时基线为无第三方依赖的 Node.js 18+。
7. manifest 固定为 GitHub Pages URL；发布门禁校验 stable tag、Git tree 和最终 ZIP SHA-256。
8. 安全更新只提高提醒级别，仍不下载、不安装，完全由用户选择。
9. 不收集匿名指标；请求不上传本地版本、Agent 或项目数据。

仍需评审确认：四个目标 Agent 的真实验收安排，以及旧版本迁移活动覆盖哪些安装渠道。公共 manifest 的发布 owner 已收敛到上述 Release 后跟进提交与 CI 门禁；上一稳定版 manifest 始终保留在 Git 历史和对应 Release 中作为恢复依据。

## 22. 建议评审结论模板

```text
结论：接受 / 修改后接受 / 拒绝

必须修改：
- ...

延后到 v0.2：
- ...

已接受的关键取舍：
- 检查周期：
- 提醒去重：
- 支持运行时：
- 安全更新交互：
- 远端 manifest owner：

评审人：
日期：
```

## 23. 参考资料

- [Agent Skills Specification](https://agentskills.io/specification)
- [GitHub CLI gh skill update](https://cli.github.com/manual/gh_skill_update)
- [Claude Code Plugin auto-update](https://code.claude.com/docs/en/discover-plugins#configure-auto-updates)
- [Gemini CLI Extension reference](https://geminicli.com/docs/extensions/reference/)
- [Codex Skills and Plugins](https://developers.openai.com/codex/skills-and-plugins)
- [Vercel Labs skills](https://github.com/vercel-labs/skills)
