---
title: "Review and revert agent changes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/review-code-edits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Review and revert agent changes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits-2.md
---

# Review and revert agent changes

> Source: https://code.visualstudio.com/docs/agents/run/review-code-edits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Review and revert agent changes.

Use this guide to review agent changes, request revisions, and undo unwanted edits in a folder, worktree, or cloud session.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with agents">
Follow a hands-on tutorial to build an app with AI agents in VS Code.

* [Start agentic coding tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agents-tutorial.md)

</div>

<a name="review-agent-changes"></a>

## Choose your review approach

You can review agent changes in diffs. Depending on your harness and window, a working set also lets you keep or undo individual changes, files, or all pending edits. Use the table to find the review controls available for your setup.

| Setup | Primary review approach |
|-------|-------------------------|
| Copilot harness in the editor window | Review pending edits in the working set. You can also compare diffs. |
| Claude or Codex harness in the editor window | Compare saved changes in diffs. |
| Agents window | Compare diffs in the Changes view. |
| Cloud session | Review pull request diffs. |
| Local harness feature(local-harness) | Review pending edits. See also Local-specific behavior. |

To check which harness your session uses, see [Identify your current agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

Agents can change files through editing tools, terminal commands, scripts, and MCP tools. Review the resulting files before you commit or integrate them, including changes that might not appear in a tool-specific list.

For keyboard and screen reader access to a diff, use the [Accessible Diff Viewer](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md), which presents changes in a unified patch format.

<a name="review-copilot-working-set-changes"></a>

## Review pending edits with the working set

When you use Copilot and Local harness feature(local-harness) sessions in the editor window, supported file edits are tracked as pending review (working set). Keep retains the changes and clears their pending-review state. Undo reverts them without rewinding the agent conversation.

Pending edits are already saved to disk, so running your application or tests uses the changed files. You don't need Git to review them, and Keep doesn't stage or commit them.

To review pending edits:

1. Open a file from the changed-files list in the Chat view.

1. Review the highlighted changes in the editor. Use the kbstyle(Up) and kbstyle(Down) controls in the editor overlay to navigate between edits.

1. Select Keep or Undo beside an individual change, or use the file-level or all-files review controls to resolve multiple pending edits at once.

Staging changes in the Source Control view automatically keeps the corresponding pending edits.

> [!NOTE]
> The working set only tracks changes from supported agent edit tools. Changes made through terminal commands, scripts, or other untracked tools don't appear. Review these changes separately, and use Source Control to inspect changed and untracked files when the folder uses Git.

### Configure review controls

* setting(chat.editor.workingSet.enabled) feature(editor-working-set) (Copilot only): Show the working set. Defaults to true.

* setting(chat.editing.revealNextChangeOnResolve): Set to false to stay at the current change after keeping or undoing an edit, instead of navigating to the next pending change.
