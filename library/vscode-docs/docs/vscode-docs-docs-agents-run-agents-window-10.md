---
title: "Use the Agents window: Work with multiple chats in a session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Work with multiple chats in a session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-11.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Work with multiple chats in a session.

## Work with multiple chats in a session

For related conversations, select + (New Nested Session) on a supported session's row. Keep its folder, or choose another folder, New Worktree, or No Workspace, where supported. The nested session uses the parent's harness by default and stays on the same host.

For shared context, chat tabs, side chats, and moving conversations, see [Run multiple chats in a session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md). To choose another harness, see [mixed-harness chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) feature(mixed-harness-chats).

## Compare model results

Run the same prompt with multiple models or harnesses to compare responses or isolated code changes. See [Compare model results](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md) for setup, judging, and synthesis options.

## Continue in another interface

To edit or debug alongside a supported project conversation, select Open in Editor in the title bar. To return, select Open in Agents, then select the existing session. Check the [supported session types and continuation requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

For continuity across apps and devices, use [GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments). For VS Code-specific remote access, use [SSH or dev tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). Keep the host and its required application or service running.

## Finish a pull request with agent merge

feature(agent-merge)

Agent merge monitors a session's pull request and asks the agent to address blockers. It can address reviews, fix failed required checks, resolve conflicts or update a branch, and optionally merge the result. It requires setting(chat.agentMerge.enabled) and a supported session.

> [!CAUTION]
> Agent merge starts agent turns, changes and syncs the pull request branch, and consumes model requests. Enabling it changes the session to [Autopilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) with [Assisted permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md). Review its options before enabling automatic merging.

1. Enable setting(chat.agentMerge.enabled) and open a session associated with a pull request.

1. Select Agent merge in the title bar, and then select Enable agent merge.

1. Review the options in its menu. You can also run Configure agent merge for Active Session from the Command Palette.

    * Blockers: select Address Reviews, Fix CI Failures, or Resolve Conflicts and Behind Branches.
    * Merge Pull Request: choose Off to leave merging to you, If Unchanged to merge only if the agent makes no changes, or When Ready to merge after the selected work and required checks and approvals.

These choices are also available when you select Agent merge in the Create PR form. For all options, see the [agent merge settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md).

For a draft pull request, use Mark Ready in Changes when it is ready for review. While blockers are being addressed, this action is in the action menu.

Agent merge waits for required checks and rechecks readiness before merging or adding the pull request to the merge queue. It turns off if the session starts tracking another branch or pull request.

## Finish a pull request with agent merge (cont. 1)

To review the changes from the most recent agent merge repair cycle, open the Changes view and select Agent merge Changes from the changeset dropdown. This changeset compares the latest completed agent merge repair turn with the preceding completed user turn. It remains empty after your latest message until agent merge completes another repair turn.

To stop monitoring the pull request, select Agent merge in the title bar, and then select Disable agent merge.
