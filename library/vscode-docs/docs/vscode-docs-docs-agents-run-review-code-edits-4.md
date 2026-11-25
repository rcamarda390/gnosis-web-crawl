---
title: "Review and revert agent changes: Restore a checkpoint"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/review-code-edits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Review and revert agent changes: Restore a checkpoint."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits-3.md
---

# Review and revert agent changes

> Source: https://code.visualstudio.com/docs/agents/run/review-code-edits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Review and revert agent changes: Restore a checkpoint.

## Restore a checkpoint

Checkpoints are enabled by default for supported chat sessions. Before processing each request, VS Code creates a snapshot of affected workspace files. Set setting(chat.checkpoints.enabled) to control checkpoints.

To restore your workspace to an earlier checkpoint:

1. Navigate to a previous request in the conversation.

1. Hover over the request and select Restore Checkpoint.

Screenshot showing the Restore Checkpoint action in the Chat view.

1. Confirm that you want to restore the checkpoint.

VS Code removes subsequent requests from the conversation history and restores the workspace files to their state at the checkpoint.

> [!IMPORTANT]
> A checkpoint restores affected workspace files and chat history. It doesn't reverse completed terminal commands, network requests, deployments, or changes that tools made to external services. Use Git and the external service's recovery controls for those effects.

## Require approval before sensitive edits

For supported edit tools, setting(chat.tools.edits.autoApprove) uses glob patterns to request confirmation before an edit is saved. This is separate from reviewing the resulting files afterward.

In Copilot sessions, Allow all, global auto-approval, or an applicable saved approval for the exact file can allow an edit without another prompt. These rules don't prevent file reads or protect against every write made through terminal commands or other tools. See [approval behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) and [sandbox file restrictions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) for the corresponding controls.

When these rules are evaluated, the following configuration automatically approves edits except to JSON files in .vscode folders and files named .env:

```json
{
  "chat.tools.edits.autoApprove": {
    "**/*": true,
    "**/.vscode/*.json": false,
    "**/.env": false
  }
}
```

## Local harness-specific behavior

feature(local-harness)

Local harness sessions and existing extension-host sessions use the shared review process. In these sessions, discarding changes in Source Control also discards their pending edits.

### Auto-accept edits

For Local harness sessions, use setting(chat.editing.autoAcceptDelay) to automatically keep pending edits after a configurable delay. Hover over the editor overlay controls to stop the countdown.

> [!IMPORTANT]
> If you automatically keep all edits, review the changes before you commit them in Source Control. Learn more about the [security considerations of using AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md).

## Related resources

* [Delegate two tasks without mixing their changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md)
* [Agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
* [Security considerations for using AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
