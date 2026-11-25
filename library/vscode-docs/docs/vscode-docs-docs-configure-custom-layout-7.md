---
title: "Custom Layout: Locked editor groups"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/custom-layout.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Layout: Locked editor groups."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-custom-layout-6.md
---

# Custom Layout

> Source: https://code.visualstudio.com/docs/configure/custom-layout.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Layout: Locked editor groups.

## Locked editor groups

When using multiple editors, it's common to have one or more that you want to always keep visible. The locked editor group feature, where an entire editor group is locked and visible, provides a stable display and any request to open a new editor will create it in another group. You can tell whether an editor group is locked by the lock icon in the editor group tool bar.

Locked editor group with lock icon highlighted

You can lock an editor group by selecting Lock Group from the editor tool bar More Actions ... dropdown or running the View: Lock Editor Group command.

Lock Group command in the editor tool bar More Actions dropdown

You can unlock an editor group by clicking on the lock icon or running the View: Unlock Editor Group command.

Locked groups behave differently than unlocked groups:

* New editors will not open in a locked group unless explicitly moved there (for example, via drag and drop).
* If a new editor skips a locked group, it will either open in the most recently used unlocked group or create a new group to the side of the locked one.
* The locked state of an editor group is persisted and restored across restarts.
* You can lock empty groups as well, allowing for a more stable editor layout.

The primary use case is for [terminals in the editor area](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md). For example, you might want to edit text on the left and have a terminal on the right that is always visible. When a terminal editor is created and moved to the side, it will automatically lock. This means that even when the terminal on the right is focused, opening a file will open it on the left side without needing to manually change focus first.

Auto locking groups can be configured using the setting(workbench.editor.autoLockGroups) setting, which defaults to only terminal editors but any editor type can be added to get the same behavior.

Auto Lock Groups setting with Terminal checked in the Settings editor

## Locked editor groups (cont. 1)

The commands related to editor group locking:

* View: Lock Editor Group - Lock the active editor group.
* View: Unlock Editor Group - Unlock the active locked editor group.
* View: Toggle Editor Group Lock - Lock or unlock the active editor group.

You must have more than one editor group for these commands to be available.

## Next steps

Read on to find out about:

* [Visual Studio Code User Interface](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) - A quick orientation to VS Code.
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
