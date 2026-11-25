---
title: "Configure the Agents window: Monitor sessions from the application icon (Preview)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure the Agents window: Monitor sessions from the application icon (Preview)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration-3.md
---

# Configure the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure the Agents window: Monitor sessions from the application icon (Preview).

## Monitor sessions from the application icon (Preview)

Enable setting(sessions.showApplicationBadge) to show how many unarchived sessions need attention on the macOS dock, Linux launcher, or Windows taskbar icon. The setting defaults to true in Insiders and false in Stable.

The badge counts sessions that:

* Have unread results and are no longer in progress.
* Are waiting for input.
* Have failing CI checks on an open, non-draft pull request and are no longer in progress.

Unread sessions still in progress aren't counted. Reading or archiving a session removes it from the count when it no longer needs attention.

## Next steps

* [Choose an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) - compare options, select a harness, and review its setup requirements.
* [Use the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) - start, monitor, review, and finish agent sessions across workspaces.
* [AI settings reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md) - review settings for agents and chat.
