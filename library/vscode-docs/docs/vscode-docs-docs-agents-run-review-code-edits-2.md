---
title: "Review and revert agent changes: Review changes by comparing diffs"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/review-code-edits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Review and revert agent changes: Review changes by comparing diffs."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits-3.md
---

# Review and revert agent changes

> Source: https://code.visualstudio.com/docs/agents/run/review-code-edits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Review and revert agent changes: Review changes by comparing diffs.

## Review changes by comparing diffs

For Claude or Codex harness sessions in the editor window, the Agents window, and cloud sessions, compare diffs instead of keeping or undoing pending edits.

<a name="compare-editor-session-changes"></a>

In the editor window, a pill above the chat input shows the number of affected files and diff statistics. Copilot harness sessions can use this presentation by selecting Show Pill from the working set context menu.

Use any of these review options:

* Select the changed-files pill to open a multi-diff editor with all changes.

* Select a changed file in the agent's response to open its diff.

* In the editor, use the [Source Control view](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) to review changed and untracked files when the folder uses Git.

## Review changes in the Agents window

1. Open the Changes view in the side panel by using the layout controls in the title bar, or use the kb(workbench.action.toggleAuxiliaryBar) keyboard shortcut.

1. Select a file in the Changes view to open a diff of the agent's edits.

    Other Files groups edits outside the workspace, such as session plans, which aren't committed with workspace changes. Also check Source Control for untracked files and changes made outside tracked edit tools.

    > [!TIP]
    > Use the Branch Changes dropdown to choose which changeset to review.

1. Select Mark as Reviewed in a file's toolbar to track files you've reviewed in the Branch Changes changeset.

The reviewed state clears if you or the agent changes the file again.

<a name="review-sessions-and-cloud-pull-requests"></a>

## Review cloud changes

Review the session's pull request on GitHub, or check out its branch locally to inspect and revise the changes.

## Customize change review in the Agents window

By default, selecting a file in the Changes view opens a multi-file diff editor with all the session changes. To open a focused single-file diff, enable setting(sessions.changes.openSingleFileDiff).

Use the diff toolbar to show the editor beside chat or in a modal window. Select More Actions (...) > Diff View to choose Inline, Side by Side, or Automatic. Automatic switches to inline when the editor is too narrow for side-by-side diffs.

#### Configure word wrap in diff editors

feature(agents-window-word-wrap)

Control how diff editors in the Changes view wrap long lines with setting(sessions.diffEditor.wordWrap). This setting has the following values:

* inherit (default): Follow the setting(editor.wordWrap) setting.
* on: Wrap lines at the editor viewport width.
* off: Never wrap lines.

This setting is independent of [word wrap in code editors](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md).

To change it from a diff editor, select More Actions (...) > Word Wrap.

## Provide feedback and request revisions

You can ask the agent to revise its work from any review workflow. Send a follow-up prompt, edit the files directly, or provide inline feedback in the Agents window.

To act on existing review feedback or failing checks without switching conversations, use [Fix Checks and Address Comments in the sessions list](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md).

## Provide inline feedback to the agent

1. In the Agents window, open a file from the Changes view.

1. Select a range of code in the diff, and enter feedback in the inline comment box.

1. Add feedback to other changes as needed, and then select Submit Feedback to send all comments to the agent.

The agent reads your comments, makes the requested edits, and resolves each comment. Resolved comments disappear from the diff view.
