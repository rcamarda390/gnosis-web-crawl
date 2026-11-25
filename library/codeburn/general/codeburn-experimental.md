---
title: "Experimental"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/experimental
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Experimental."
relates_to:
---

# Experimental

> Source: https://codeburn.app/docs/experimental · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Experimental.

Useful, but not settled. Flags and output on this page may change between releases.

## context

Breaks down what fills a session's context window, by role, block type, and tool. With no session argument in a terminal it opens an interactive browser.

```
codeburn context                 # interactive browser
codeburn context --list          # list recent sessions to pick from
codeburn context <session>       # one session
codeburn context <session> --full
codeburn context <session> --json
codeburn context --provider codex
```

| Flag | Description |
| --- | --- |
| --list | List recent sessions to pick from |
| --full | Cover the whole session history instead of the live post-compaction window |
| --json | JSON output |
| --provider <provider> | claude (default) or codex |

## codex-tps

A retrospective generated-tokens-per-second estimate for Codex, derived from checkpoints already written to a rollout file. It is not a live decode-speed meter. With no session argument it picks the newest Codex rollout.

```
codeburn codex-tps               # newest rollout, last 10 checkpoints
codeburn codex-tps --limit 50
codeburn codex-tps --watch 5     # refresh as new checkpoints land
codeburn codex-tps --json
```

| Flag | Description |
| --- | --- |
| --limit <n> | Recent checkpoints to scan (default 10) |
| --watch <seconds> | Refresh continuously while Codex writes checkpoints (default 0, off) |
| --json | JSON output; cannot be combined with --watch |

## antigravity-hook

Installs or removes exact usage capture for the Antigravity CLI by configuring its status-line command. This covers CLI (agy) sessions only — IDE sessions are read from local .db files automatically and need no hook.

```
codeburn antigravity-hook install
codeburn antigravity-hook install --force
codeburn antigravity-hook uninstall
```

--force replaces an existing custom Antigravity CLI status-line command. Uninstall restores the previous status line when there was one.
