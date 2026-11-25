---
title: "Changelog: 0.9.26 - 2026-10-11"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: 0.9.26 - 2026-10-11."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-5.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-7.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: 0.9.26 - 2026-10-11.

## 0.9.26 - 2026-10-11

Upgrade note: the daily cache moves from v34 to v74 and the session cache converts to the day-piece layout once. The first run after updating re-reads your history and can take longer than usual. Totals for past days can change, because the money fixes below re-derive settled days.

## Added

- CodeBurn for VS Code. Extension 1.0.0 for VS Code, Cursor, Windsurf, Antigravity and VSCodium: today's spend in the status bar, an activity bar summary with quotas and Optimize findings, and the desktop dashboard in an editor tab. It bundles this CLI and sends no telemetry. (#1670)
- Amp support. Reads Sourcegraph Amp's local thread mirror. Calls are priced from the model's token rates and marked estimated. (#1578, #1604)
- Command Code support. Reads the cmd CLI's session transcripts, keeps the cost Command Code recorded, and shows its 5-hour, weekly and monthly quota windows. (#1658, #1682, #1734)
- ClinePass quota from the Cline sign-in, with a clear "Cline login expired" status and how to renew it. (#1682, #1736)
- Pull request view shows how each PR went. Per PR: one shot or the number of follow-up rounds (pushes after gh pr create), review runs with their cost, time to merge, and a split of cost into building, review runs and after the first review. Local data only, no GitHub calls. A subagent whose description names exactly one PR folds into that PR. Totals do not change, only which PR holds the money. (#1733)
- PR cards state the whole story. A run that pushes a branch is charged to that branch's PR. Every card shows status, follow-ups, reviews and the spend from other work in the same session. Tables are compact and have tooltips. (#1737)
- "Why did this session cost this." A view for Claude Code sessions in the desktop app and --why on the CLI. (#1645)
- Cursor usage syncs automatically from cursor.com with the app's login, replacing local estimates, with a status line and an on/off switch in the desktop, Mac and Windows apps. codeburn import cursor <file.csv> does the same from an exported CSV. (#1637, #1638, #1558)
- Cursor Enterprise team seats connect to the team on-demand meter. (#1553)

## Added (cont. 1)

- Estimated dollars carry a ~ in every view, including the headline totals on the desktop, Mac, Windows and GNOME apps (share of estimates over 1%). codeburn overview says how much Cursor spend is priced from local files rather than Cursor's bill. (#1657, #1722, #1615)
- Google AI Pro and Ultra plan presets and the Antigravity tier label in codeburn quota. (#1683)
- Devin plan and quota from the Devin CLI cache. (#1606)
- Projects follow the git repository. Clones and worktrees sharing an origin are one project everywhere, a deleted sibling clone joins its repository by folder name, and project link puts a non-git folder into a repo project. (#1691, #1692, #1695)
- Sessions list folds subagent sessions into their parent row. On one real list, rows went from 3,163 to 1,407 with totals unchanged. Top sessions include their folded subagents. (#1690, #1694)
- Project picker in the desktop top bar, scoped to the current session of the app. (#1680)
- Optimize flags sessions with a prompt cache hit rate under 80%. (#1536)
- Peak and off-peak usage for first-party DeepSeek and Z.ai routes, with a live status command. (#1561)
- Model names are consistent across providers (Opus 4.8, GPT-5.5, GPT-5.6 Luna). (#1531)
- Codex thread names show from session_index.jsonl. (#1687)
- Fable and Mythos 5 report a 1M context window. (#1522)
- Trend chart in the menu bar has a Cost / Tokens toggle. (#1603)
- Terminal dashboard: mouse tracking is off by default so text selection works; m turns it on. (#1562)
- Telemetry for CLI error causes, provider read failures and update results. Fixed enums only, no paths. (#1702)
