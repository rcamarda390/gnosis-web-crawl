---
title: "Save, sync, and query session history: What gets tracked"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/sessions/session-history.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Save, sync, and query session history: What gets tracked."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history-2.md
---

# Save, sync, and query session history

> Source: https://code.visualstudio.com/docs/agents/run/sessions/session-history.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Save, sync, and query session history: What gets tracked.

## What gets tracked

The local session store records:

* Session metadata: repository, branch, working directory, timestamps, and the agent or participant.
* Conversation turns: user messages and assistant responses.
* Files touched: file paths from tool calls.
* External references: pull request numbers, issue numbers, and commit SHAs.

Data is stored in a local SQLite database. Before syncing, VS Code filters detected secrets as described in Privacy and data control.

## Reindex the session store

If sessions are missing or the database becomes corrupted, rebuild the index:

```prompt
/chronicle:reindex
```

You can also run Reindex Sessions (github.copilot.chronicle.reindex) from the Command Palette.

Reindex after restoring session files from a backup, an unexpected crash, manually deleting session directories, or turning session sync back on.

## Settings reference

| Setting | Default | Description |
|---------|---------|-------------|
| setting(github.copilot.chat.localIndex.enabled) | true | Enable local session tracking (prerequisite for sync) |
| setting(chat.sessionSync.enabled) | false | Sync sessions to your GitHub account (Experimental) |
| setting(chat.sessionSync.excludeRepositories) | [] | Repository patterns to exclude from sync (Experimental) |

## Related content

* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) - Create and organize agent sessions
* [Security](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) - Copilot security and privacy
* [Diagnose prompt caching with the Cache Explorer](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-cache-explorer.md) - Find where sessions waste tokens
