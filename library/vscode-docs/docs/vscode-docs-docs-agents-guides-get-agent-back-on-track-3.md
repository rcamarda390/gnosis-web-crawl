---
title: "Get an agent back on track: Recover unwanted changes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Get an agent back on track: Recover unwanted changes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track-4.md
---

# Get an agent back on track

> Source: https://code.visualstudio.com/docs/agents/guides/get-agent-back-on-track.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get an agent back on track: Recover unwanted changes.

## Recover unwanted changes

To revert specific pending edits without changing the conversation, use Undo in the editor's review controls or the working set feature(editor-working-set). Copilot harness sessions support this workflow in the editor window, even without Git. The working set only includes edits made through tracked edit tools, not terminal commands. Use Source Control, if available, or edit the files yourself to revert changes outside the working set. Local harness sessions feature(local-harness) also support undoing pending edits. See [review controls by harness and interface](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

Use a checkpoint when you can identify the last request before the agent's workspace changes went wrong. Restoring the checkpoint returns affected workspace files and chat history to that point.

In supported chat sessions, checkpoints are enabled by default and created automatically before each request is processed. Send a request to establish a checkpoint before the agent makes changes. You don't need to create one manually.

Before you restore:

1. Review the changed files for the requests you plan to remove.
1. Check for completed actions outside the workspace.
1. Record any error output or decisions that you need for the revised request.

After you restore, restate the task with the missing constraints and expected validation.

> [!IMPORTANT]
> Checkpoints don't reverse terminal commands, network requests, deployments, or changes to external services. Use Git or the external system's recovery controls to reverse those effects. Checkpoints are temporary and don't replace Git version control.

For the complete procedure and scope, see [restore a checkpoint](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).

## Reset conversation context

Recovery sometimes requires changing the conversation rather than the code. Choose the option that matches how much context remains useful.

## Compact the current conversation

Use /compact when you want to continue the same task but the conversation contains old exploration, repeated output, or details that no longer matter. Tell the agent which facts to retain:

```prompt
/compact Retain the approved API contract, the root cause of the pagination failure, the files changed so far, and the required test commands. Discard superseded approaches and repeated command output.
```

Compaction summarizes earlier history. It doesn't change workspace files. Learn more about [compacting conversation context](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Fork the conversation

Fork from a checkpoint when you want to explore a different approach while preserving the original conversation. You can compare the results and return to the original session if the alternative is not useful.

A fork creates separate conversation history, but it doesn't always provide separate files. Depending on the session type, the fork might share the same folder or Git worktree. Use a separate worktree-isolated session when both approaches must modify files independently. Learn more about [forking a chat session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

## Start a new chat in the session

If the work still belongs in the same workspace but the conversation contains conflicting instructions or repeated corrections, [start another chat in the session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), where supported. The new chat doesn't inherit the other chats' history. Keep the session's folder or worktree selected to continue with the same files and code changes.

Provide the accepted decisions, current state, and validation criteria in the new prompt. Starting a chat doesn't remove saved files, applicable custom instructions, or persistent memory. If the harness doesn't support multiple chats in a session, start a new session instead.
