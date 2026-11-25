---
title: "Staging and committing changes: Stage specific lines or code blocks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Staging and committing changes: Stage specific lines or code blocks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-3.md
---

# Staging and committing changes

> Source: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Staging and committing changes: Stage specific lines or code blocks.

## Stage specific lines or code blocks

Instead of staging entire files, you can also stage specific parts of a file. Partial staging enables you to create focused commits. For example, if you've made formatting changes and bug fixes in the same file, you can commit them separately with appropriate commit messages.

You can perform partial staging from the diff editor:

1. Select a file in the Changes list to open the diff editor.

1. Select the lines you want to stage.

1. Use the Stage button in the gutter of the diff editor next to your selection to stage only those lines.

Screenshot showing the action to stage selected lines in the diff editor.

    You can also right-click the selection and choose Stage Selected Ranges or run Git: Stage Selected Ranges from the Command Palette.

## Unstage changes

To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modifications.

Screenshot showing the action to unstage changes in the Source Control view.

Similarly, you can also unstage specific lines or code blocks from the diff editor using the Unstage button in the gutter next to your selection.

## Commit your changes

1. Select each file in Staged Changes to review the content that will be committed.

1. Enter a message in the commit message input box that describes the change, such as Fix validation for empty names.

1. Select Commit.

The committed changes disappear from Staged Changes and appear in the [Source Control Graph](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md). Unstaged edits remain in Changes. The commit is local until you [push it](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).

If Git asks you to configure your name or email, follow the [quickstart prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md).

### Write commit messages

A commit message helps others understand what changed and why. Use a short summary for the first line. For a longer explanation, use the editor for commit messages.

> [!TIP]
> To cycle through your previous commit messages, press kb(history.showPrevious) and kb(history.showNext) while focused in the commit message input box.

### Commit changes

The Commit button uses your staged changes. If nothing is staged, the behavior depends on your Git settings and VS Code can prompt you to stage changes. Stage explicitly when you want to control the commit's contents.

To commit all changes at once, select More Actions (...) > Commit > Commit All. Review all pending files before using this action.

## Undo or discard changes

Choose the action that matches the state of your work. Unstaging, undoing a commit, and discarding edits have different effects.

| Goal | Action | Effect |
|------|--------|--------|
| Keep edits but remove them from the next commit | Unstage | Preserves working files. |
| Correct the most recent unpushed commit | Amend | Replaces that commit with a new one. |
| Remove the most recent unpushed commit but keep its changes | Undo Last Commit | Changes local history and preserves edits. |
| Reverse a commit already shared with others | Revert the commit | Adds a new commit without rewriting shared history. |
| Remove uncommitted edits | Discard | Removes work. Recovery is not guaranteed. |

## Amend the previous commit

If you need to modify your most recent commit, you can amend it instead of creating a new commit. This is useful for adding forgotten changes or correcting the commit message.

To amend a commit, select the Commit button dropdown and select Commit (Amend), or use the Commit Staged (Amend) option from the More Actions (...) menu.

> [!CAUTION]
> Only amend commits that haven't been pushed to a shared repository. Amending pushed commits rewrites history and can cause issues for other collaborators.
