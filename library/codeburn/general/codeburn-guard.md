---
title: "Guard"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/guard
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Guard."
relates_to:
---

# Guard

> Source: https://codeburn.app/docs/guard · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Guard.

Opt-in, removable Claude Code hooks that watch session cost while you work.

## Usage

```
codeburn guard install               # this project's .claude/settings.json
codeburn guard install --global      # ~/.claude/settings.json
codeburn guard install --project /path/to/repo
codeburn guard install --statusline  # also configure the guard status line
codeburn guard status                # caps, install locations, flagged projects
codeburn guard refresh               # recompute the session-opener flag list
codeburn guard allow                 # lift the hard cap for this session
codeburn guard uninstall             # remove cleanly
```

## What the Hooks Do

Install writes three hook entries into the chosen Claude Code settings file:

| Event | Behavior |
| --- | --- |
| PreToolUse | Recomputes the session's cost from its transcript. Past the soft cap it emits a one-time warning; past the hard cap it denies the tool call with a reason explaining how to lift it. |
| SessionStart (startup) | If optimize flagged waste in this project, adds a one-line opener to the session context. Stale flag lists are ignored. |
| Stop | If the session ended past the checkpoint amount with no edits and no commits, adds a non-blocking note suggesting a fresh session with a named deliverable. It never blocks the stop. |

Hooks fail open. Every error, malformed payload, or unknown event results in empty output and a zero exit, which Claude Code reads as "no opinion" — a broken guard never blocks a session.

## Caps

| Setting | Default | Effect |
| --- | --- | --- |
| softUSD | $5 | One-time in-session warning |
| hardUSD | $15 | Denies further tool calls |
| checkpointUSD | $3 | End-of-session nudge when nothing shipped |
| openerEnabled | true | Session-start openers from optimize findings |

Caps are edited in ~/.config/codeburn/guard.json; set a value to null to disable it. Per-session state and the flag list live alongside it under ~/.config/codeburn/guard/.

## Lifting the Hard Cap

```
codeburn guard allow                 # newest active guard session
codeburn guard allow <session-id>
```

The allowance applies to that one session only. Raising hardUSD in guard.json is the durable alternative.

## Install and Uninstall Are Reversible

Installs go through the same journal as every other change CodeBurn applies, so codeburn act undo <id> reverses them. guard uninstall removes only CodeBurn's own hook entries and leaves your hooks in place; the status line is only replaced if you asked for it and no other status line was configured.

## Flags

| Flag | Description |
| --- | --- |
| --global | Target ~/.claude/settings.json |
| --project <path> | Target <path>/.claude/settings.json |
| --statusline | Install only: also configure the guard status line (skipped if one already exists) |
