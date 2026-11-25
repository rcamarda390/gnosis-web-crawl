---
title: "Provider Notes: KiloCode"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/provider-notes
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Provider Notes: KiloCode."
relates_to:
  - by-subject/codeburn/general/codeburn-provider-notes.md
---

# Provider Notes

> Source: https://codeburn.app/docs/provider-notes · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Provider Notes: KiloCode.

## KiloCode

Cline-family VS Code extension. CodeBurn reads ui_messages.json from each task directory and extracts token usage from api_req_started entries. Roo Code support was removed in 0.9.26 because the project is archived, so Roo spend no longer shows.

## Amp

Reads the local thread files of Sourcegraph's Amp. Every call is priced from the model's token rates and marked estimated; Amp's own credits are not converted. Thread files carry no working folder, so Amp sessions group under Amp rather than a repository, and no tool calls are captured.

## Command Code

Reads the cmdCLI's session transcripts and keeps the cost Command Code recorded for each call, including $0 for free models. A call without a recorded cost is priced from tokens and marked estimated. codeburn quota shows its 5-hour, weekly and monthly windows.

## Multiple Claude Directories

If you run Claude Code under more than one account or profile, pointCLAUDE_CONFIG_DIRS at all of them:

```
CLAUDE_CONFIG_DIRS=~/.claude-work:~/.claude-personal codeburn
```

Sessions merge into one row per project. Use : on POSIX, ; on Windows. Missing or unreadable directories are skipped.

## Projects Follow the Repository

Clones and worktrees that share a git origin are one project everywhere, and a deleted clone joins its repository by folder name. To put a folder that is not a git repository into a repository project, link it:

```
codeburn project link ~/crewroom crewroom   # folder, then the project name shown in the list
codeburn project unlink ~/crewroom
codeburn project links
```

## Adding a New Provider

Adding a provider is a single file. See src/providers/codex.ts for an example. New providers go through src/providers/index.ts. Lazy-load anything that pulls a heavy native dependency.
