---
title: "Changelog: Changed (Linux packaging)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Changed (Linux packaging)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-65.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-67.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Changed (Linux packaging).

## Changed (Linux packaging)

- The snap asks for the log directories it reads, not each tool's whole home. The first Snap Store submission declared a personal-files read of every AI tool's root - $HOME/.claude, $HOME/.codex, $HOME/.cursor and the rest - and that interface is recursive, so it granted read of every credential file those roots hold. Each entry now names the subdirectory the provider actually opens (.claude/projects, .codex/sessions, .cline/data, .vibe/logs/session, .dsh/sessions, .kiro/sessions, .quickwork/{profiles.json,sessions,metrics}, .config/Claude/local-agent-mode-sessions, .config/Open Design/{runs,data/runs,namespaces}), two are single files (.forge/.forge.db, .zcode/cli/db/db.sqlite), and the editor entries name only the extension folders holding transcripts instead of the editor's whole configuration. Five providers that were missing entirely and would have shown no data are declared - opencode, crush, goose, kilo, kimi-code - and four roots stay roots only because the file the provider opens sits directly in them (.config/github-copilot, .local/share/{opencode,crush,kilo}). One credential file is now requested openly rather than implicitly: .claude/.credentials.json, read-only, for the live plan gauge. Codex's equivalent would need write access to the Codex CLI's own auth.json to rotate the token, so neither it nor a Codex root is declared and the Codex live gauge is disabled under $SNAP; Codex usage and cost are unaffected, they come from the session rollouts. Two consequences inside the snap: .lingtai is dropped, because its per-agent log directory needs a wildcard the interface has no form for, and optimize, context-budget and act no longer see the user-scope ~/.claude/settings.json, agents/, skills/ and commands/ - project-scope copies still work through the home plug. Nothing outside the snap changes.

## Fixed (Desktop & Menubar)

- The menubar stops killing its own cold cache rebuild. On a large corpus after the 0.9.20 cache-version bump, the menubar never completed a single fetch: every child was killed at exactly 45 seconds, and each kill left the session-refresh.lock behind for the next one to wait out. Four things were wrong and all four are fixed. The 45-second cap was a TOTAL-runtime kill, so it is now the same no-output watchdog the desktop app got in #1096 - spawns and the resident codeburn serve alike set CODEBURN_PROGRESS=1, the window restarts on every byte of stdout or stderr (the CLI heartbeats every 10 seconds while parsing, and now also while WAITING on the refresh lock, which was the silent stretch that mattered), and only a genuinely mute child is killed, with the same 10-minute cold floor until the first payload lands and the same 15-minute absolute ceiling behind it. Kills are SIGTERM first and SIGKILL only after a 5-second grace, and the refresh lock now arms the same signal cleanup the hydration lock has, so a killed holder unlinks its own lock instead of leaving one. A lock that was abandoned anyway is recovered immediately rather than after 90 seconds: a waiter takes over a lock whose recorded holder pid is gone, or whose heartbeat has frozen, and the waiter's own budget is now derived from the stale window so it can never again expire before the gate it is waiting for opens - a live holder, whose heartbeat keeps the mtime fresh and whose pid answers, is never taken from. The resident child's fixed 60-second warm request cap becomes a silence window that each progress frame restarts, and a spent restart budget is a five-minute cooldown rather than leaving the resident dead for the rest of the app run. Serve orphans get three new backstops: the app closes its end of a retired child's stdin (dropping the handle was not enough - the pipe stayed alive inside the Process), reaps every child it started synchronously at quit before the async shutdown can be skipped, and records the child's pid and command line so a serve orphaned by a crash is reaped on the next launch. On the CLI side a serve child's final exit no longer runs through the process.exit an in-flight request has monkeypatched, and its post-drain cleanup is bounded like the drain. (#1117)
