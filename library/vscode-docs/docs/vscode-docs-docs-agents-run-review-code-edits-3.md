---
title: "Review and revert agent changes: Add pull request review comments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/review-code-edits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Review and revert agent changes: Add pull request review comments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits-4.md
---

# Review and revert agent changes

> Source: https://code.visualstudio.com/docs/agents/run/review-code-edits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Review and revert agent changes: Add pull request review comments.

## Add pull request review comments

feature(agents-window-pr-comments)

In the Agents window, publish review comments to a session's open GitHub pull request when it uses the Copilot or Claude harness, or the [experimental Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

1. Enable the setting(chat.experimental.agentsWindowPRComments) setting.

1. Open a changed file from the Changes view and select a range of code.

1. Select Add Feedback and enter your comment.

1. Select Add PR Comment to publish the review comment. If the session is associated with multiple pull requests, the action identifies the target as owner/repository#number.

The selected range must contain only lines that are part of the pull request diff. If the range isn't eligible, VS Code reports that a pull request comment can't be added to the line.

Add PR Comment publishes the comment to GitHub and doesn't send it to the agent. To request a code change, add the comment as feedback and select Submit Feedback.

## Get a second opinion with Rubber Duck

feature(rubber-duck)

In a [Copilot harness session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md), Rubber Duck uses a complementary model to review plans, code, and tests for substantive issues. It is read-only and doesn't edit files or run commands that change your environment.

The harness might consult Rubber Duck automatically during non-trivial work. To request a review yourself, ask:

```prompt
Get a second opinion on the changes made so far.
```

You can also enter /rubber-duck <question>, such as /rubber-duck What edge cases are missing?. The harness summarizes the critique and decides how to act on it.

> [!NOTE]
> Rubber Duck requires a Claude or GPT model in the main session and an available complementary model. The additional model pass adds latency and model usage.

Learn more about the [Rubber Duck agent](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/rubber-duck).

<a name="edit-requests-and-restore-checkpoints"></a>

## Undo changes at the right scope

Choose a recovery action based on how much work you want to undo:

| Action | Applies to | Effect |
|--------|------------|--------|
| Undo pending edits | Copilot editor working sets | Reverts an individual change, a file, or all pending edits without rewinding the conversation. |
| Edit a previous request | Sessions that support request editing | Reverts file changes from that request and later requests, then resends the revised request. |
| Restore a checkpoint | Sessions with Restore Checkpoint | Restores affected workspace files to the checkpoint and removes subsequent conversation turns. |
| [Discard with Source Control](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) | Folders that use Git | Reverts selected repository changes without changing the conversation. |
| Use an external service's recovery controls | Deployments, issues, databases, and other external state | Reverses effects that checkpoints and Git don't control. |
| Undo pending edits | Local harness sessions feature(local-harness) | Reverts an individual change, a file, or all pending edits without rewinding the conversation. |

For help choosing an action, see [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).

## Edit a previous chat request

In sessions that support request editing, you can edit a previous request in your conversation history. VS Code reverts file changes made by that request and subsequent requests, and then sends the updated request to the language model.

Before you resend the request, review the affected changes so you understand which work will be removed. Select the request in the conversation, modify it, and resend it. Configure or turn off request editing with setting(chat.editRequests).

<video src="../images/chat-checkpoints/chat-edit-request.mp4" title="Video showing the editing of a previous chat request in the Chat view." loop controls muted></video>
