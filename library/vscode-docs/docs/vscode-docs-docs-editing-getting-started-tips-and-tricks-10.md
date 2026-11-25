---
title: "Visual Studio Code tips and tricks: Diffs"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Diffs."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-11.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Diffs.

## Diffs

From the Source Control view, select a file to open the diff editor. Alternatively, select the Open Changes button in the top right corner to diff the current open file.

<video src="../images/tips-and-tricks/msee-changes.mp4" title="Video showing git diff from source control." autoplay loop controls muted></video>

#### Views

Diffs use the Automatic layout by default. This layout shows changes side by side when there is enough space and switches to inline when the editor is narrow.

To choose a layout, select More Actions (...) > Diff View, and then select Inline, Side by Side, or Automatic.

Learn more about [choosing a diff layout](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) and configuring its behavior.

#### Accessible Diff Viewer

Navigate through diffs with kb(editor.action.accessibleDiffViewer.next) and kb(editor.action.accessibleDiffViewer.prev). This presents changes in a unified patch format. Lines can be navigated with arrow keys and pressing kbstyle(Enter) jumps back in the diff editor and the selected line.

diff_review_pane

#### Edit pending changes

While you're viewing changes in the diff editor, you can make edits directly in the pending changes side of the diff editor.

## Branches

Easily switch between Git branches via the Status Bar.

<video src="../images/tips-and-tricks/switch-branch.mp4" title="Video showing switch branches." autoplay loop controls muted></video>

## Staging

#### Stage file changes

Hover over the number of files and select the plus button to stage a file.

Select the minus button to unstage changes.

<video src="../images/tips-and-tricks/stage-unstage.mp4" title="Video showing git stage all." autoplay loop controls muted></video>

#### Stage selected

You can stage a portion of a file by making a text selection in a file and then choosing Stage Selected Ranges from the Command Palette or from the diff editor context menu (right-click).

## Undo last commit

Select the (...) button, and then select Commit > Undo Last Commit to undo the previous commit. The changes are added to the Staged Changes section.

<video src="../images/tips-and-tricks/mundo-last-commit.mp4" title="Video showing undo last commit." autoplay loop controls muted></video>

## See Git output

VS Code makes it easy to see what Git commands are actually running. This can be helpful when you're still learning Git or when you're debugging a difficult source control issue.

To view the Git output, select the (...) button in the Source Control view, and then select Show Git Output, use the Git: Show Git Output command, or use the Toggle Output command (kb(workbench.action.output.toggleOutput)) and then select Git from the dropdown.

## Gutter indicators

The editor provides visual cues in the gutter about where and which changes (added, changed, or remove lines) were made. See [the source control documentation](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-overview.md) for more details.

<video src="../images/tips-and-tricks/mgutter_icons.mp4" title="Video showing git gutter indicators." autoplay loop controls muted></video>

## Resolve merge conflicts

During a merge, go to the Source Control view (kb(workbench.view.scm)) and make changes in the diff view.

You can resolve merge conflicts with the inline CodeLens which lets you Accept Current Change, Accept Incoming Change, Accept Both Changes, and Compare Changes.

Git merge

Learn more about [resolving merge conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) in the source control documentation.

## Set VS Code as default merge tool

```bash
git config --global merge.tool vscode
git config --global mergetool.vscode.cmd 'code --wait $MERGED'
```

## Set VS Code as default diff tool

```bash
git config --global diff.tool vscode
git config --global difftool.vscode.cmd 'code --wait --diff $LOCAL $REMOTE'
```

## Compare file with the clipboard

Keyboard Shortcut: kb(workbench.files.action.compareWithClipboard)

Quickly compare the active file with the contents of the clipboard with the File: Compare Active File with Clipboard command in the Command Palette (kb(workbench.action.showCommands)).
