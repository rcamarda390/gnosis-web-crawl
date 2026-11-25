---
title: "Staging and committing changes: Choose a diff layout"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Staging and committing changes: Choose a diff layout."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits-5.md
---

# Staging and committing changes

> Source: https://code.visualstudio.com/docs/sourcecontrol/staging-commits.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Staging and committing changes: Choose a diff layout.

## Choose a diff layout

By default, the diff editor uses the Automatic layout. It shows a side-by-side comparison when there is enough space and switches to inline when the editor is narrow.

To choose a layout, select More Actions (...) > Diff View, and then select one of these options:

* Inline: shows changes within one editor.
* Side by Side: shows the original file on the left and your changes on the right.
* Automatic: switches between side-by-side and inline based on the editor width.

The following example shows a side-by-side comparison:

Screenshot showing a side-by-side comparison of file versions in the diff editor.

The inline layout shows the changes within one editor:

Screenshot showing inline changes between file versions in the diff editor.

The default width threshold for the Automatic layout is 900 pixels. Configure it with setting(diffEditor.renderSideBySideInlineBreakpoint). You can also configure the underlying layout behavior directly with setting(diffEditor.renderSideBySide) and setting(diffEditor.useInlineViewWhenSpaceIsLimited).

## Stage and revert from the diff editor

The diff editor includes a gutter with Stage and Revert buttons next to each change. These buttons let you:

* Stage individual code blocks or lines directly from the diff view
* Revert specific changes without affecting other modifications

If you select specific lines in the diff editor, the buttons operate only on your selection.

You can hide the diff editor gutter with the setting(diffEditor.renderGutterMenu) setting.

> [!CAUTION]
> Revert removes the selected working changes. It is not the same as unstaging them. See discard changes.

## Editor gutter indicators

The editor shows gutter indicators next to line numbers to identify changes. Green marks added lines, blue marks modified lines, and a red triangle marks deleted lines. Select an indicator to open an inline diff preview.

Screenshot showing an inline diff preview opened from an editor gutter indicator.

You can customize the indicators with these settings:

* setting(scm.diffDecorations): choose where diff decorations appear.
* setting(scm.diffDecorationsGutterAction): control what selecting a gutter indicator does.
* setting(scm.diffDecorationsGutterPattern): customize the decoration pattern.
* setting(scm.diffDecorationsGutterVisibility): show decorations always or on hover.
* setting(scm.diffDecorationsGutterWidth): set the indicator width.
* setting(scm.diffDecorationsIgnoreTrimWhitespace): ignore whitespace-only differences in decorations.

## Accessible diff viewer

For screen reader users, VS Code provides the Accessible Diff Viewer, which presents changes in a unified patch format. To open the Accessible Diff Viewer, use the More Actions (...) menu in the diff editor toolbar and select Open Accessible Diff Viewer or use the kb(editor.action.accessibleDiffViewer.next) keyboard shortcut.

Navigate through changes with Go to Next Difference (kb(editor.action.accessibleDiffViewer.next)) and Go to Previous Difference (kb(editor.action.accessibleDiffViewer.previous)) commands.

## Use the editor for commit messages

For longer commit messages, use a full editor tab instead of the input box. Make sure setting(git.useEditorAsCommitInput) is on.

1. In the Source Control view, select Commit without entering a message in the commit input box. This opens an editor tab named COMMIT_EDITMSG.

Screenshot showing the COMMIT_EDITMSG editor for writing a commit message.

1. Write the message. To complete the commit, close the editor tab or select Commit in the editor.

Screenshot showing the Commit button in the COMMIT_EDITMSG editor.

To cancel, select Cancel in the editor, or clear the message and close the tab.

Screenshot showing the Cancel button in the COMMIT_EDITMSG editor.

To use an input prompt instead, turn off setting(git.useEditorAsCommitInput) and restart VS Code. To use the editor for terminal git commit commands too, turn on setting(git.terminalGitEditor) and restart the terminal.
