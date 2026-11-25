---
title: "View source control history: View file history with the Timeline view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/sourcecontrol/history.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use View source control history: View file history with the Timeline view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-history.md
---

# View source control history

> Source: https://code.visualstudio.com/docs/sourcecontrol/history.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use View source control history: View file history with the Timeline view.

## View file history with the Timeline view

The Timeline view shows events for the file that is active in the editor. These events can include Git commits and local file saves.

1. Open a file in the editor.

1. In the Explorer view (kb(workbench.view.explorer)), expand the Timeline view.

1. Select an event to inspect the corresponding file changes.

Screenshot showing Git commits and local file saves in the Timeline view.

Use the Timeline filter to show only Git commits or to include events from other timeline providers. Learn more about the [Timeline view](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md).

To compare two committed versions of the same file:

1. In the Timeline view, right-click a Git commit and select Select for Compare.

1. Right-click another Git commit for that file and select Compare with Selected.

The diff shows the first selected revision on the left and the second on the right. This compares file revisions, not all files in those commits. To identify who last changed a particular line in the current file, use Git blame.

## View Git blame information

Git blame information identifies the commit and author that last changed a line. VS Code can show this information in the editor and in the Status Bar.

<video src="images/staging-commits/git-blame.mp4" title="Video showing Git blame information in the Status Bar and inline in the editor." autoplay muted loop controls></video>

1. Open a tracked file and place the cursor on the line you want to inspect.

1. If inline blame is hidden, run Git: Toggle Git Blame Editor Decoration from the Command Palette (kb(workbench.action.showCommands)). Use Git: Toggle Git Blame Status Bar Item to show or hide the Status Bar version.

1. Hover over the blame decoration to view commit details.

The hover includes co-author trailers. If VS Code adds [AI co-author attribution](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md) to a commit, the blame hover includes that attribution.

## Configure history views

### Configure the Source Control Graph

Use the setting(scm.graph.showIncomingChanges) and setting(scm.graph.showOutgoingChanges) settings to control whether incoming and outgoing commits appear. Use the setting(scm.graph.pageSize) setting to configure how many commits the graph loads initially and each time you load more.

### Customize blame information

* setting(git.blame.statusBarItem.enabled): shows blame information in the Status Bar.
* setting(git.blame.editorDecoration.enabled): shows blame information inline in the editor.
* setting(git.blame.editorDecoration.disableHover): hides the blame hover in the editor.
* setting(git.blame.ignoreWhitespace): ignores whitespace changes when Git determines line authorship.

Use the setting(git.blame.editorDecoration.template) and setting(git.blame.statusBarItem.template) settings to choose which commit details appear.

For example, the following template shows the commit subject, author name, and relative author date:

```json
{
  "git.blame.editorDecoration.template": "${subject}, ${authorName} (${authorDateAgo})"
}
```

Use the git.blame.editorDecorationForeground theme color to change the color of inline blame information.

## Next steps

* [Create or switch branches](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md).
* [Review and commit working changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md).
* [Fetch, pull, and push changes](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md).
