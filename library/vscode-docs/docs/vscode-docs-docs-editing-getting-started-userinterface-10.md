---
title: "User interface: Customize tab labels"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: Customize tab labels."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-11.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: Customize tab labels.

## Customize tab labels

When you have multiple files with the same name open at the same time, it can be difficult to distinguish the different tabs. To help with this, you can apply a custom display label to the tabs. You can choose for which files in your workspace you want to apply a custom label to the tab.

To enable custom display labels for tabs, set the setting(workbench.editor.customLabels.enabled) setting:

```json
    "workbench.editor.customLabels.enabled": true
```

You can specify one or more naming patterns for the tab display labels with the setting(workbench.editor.customLabels.patterns) setting. A name pattern consists of two components:

- Item - a [glob pattern](https://code.visualstudio.com/docs/editor/glob-patterns.md) that matches file paths for which to apply a custom label. For example, /static//*.html.
- Value - a template for the custom label. Templates can use variables such as ${filename}, ${extname}, ${extname(N)}, ${dirname}, and ${dirname(N)}, which are dynamically replaced with values from the file's path.

The following sample displays the /src/orders/index.html file with a tab label of orders/index.

```json
    "workbench.editor.customLabels.patterns": {
        "**/src/**/index.html": "${dirname}/${filename}"
    }
```

Screenshot of Setting editor to enable and specify custom labels for tabs

The following examples use the ${extname} variable for the file tests/editor.test.ts:

* ${filename} => editor
* ${extname} => test.ts
* ${extname(0)} => ts
* ${extname(1)} => test
* ${extname(-1)} => test
* ${extname(-2)} => ts

> [!NOTE]
> The custom tab labels also apply in the Open Editors view and in [Quick Open](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md) (kb(workbench.action.quickOpen)).

## Grid editor layout

By default, editor groups are laid out in vertical columns. For example, when you split an editor, it opens the editor to the side. You can arrange editor groups in any layout you like, both vertically and horizontally:

<video src="../images/userinterface/grid-layout.mp4" autoplay loop controls muted title="Grid Editor Layout"></video>

To support flexible layouts, you can create empty editor groups. By default, closing the last editor of an editor group also closes the group itself, but you can change this behavior with the new setting workbench.editor.closeEmptyGroups: false:

Grid Empty

There are a predefined set of editor layouts in the View > Editor Layout menu:

Grid Editor Layout Menu

By default, editors that open to the side (for example, by selecting the editor toolbar Split Editor action) open to the right-hand side of the active editor. If you prefer to open editors below the active one, set setting(workbench.editor.openSideBySideDirection) to down.

There are many keyboard commands for adjusting the editor layout by using the keyboard. If you prefer to use the mouse, you can use drag and drop to split the editor into any direction:

<video src="../images/userinterface/grid-dnd.mp4" autoplay loop controls muted title="Grid Editor Drag and Drop"></video>

> [!TIP]
> If you press and hold the kbstyle(Alt) key while hovering over the toolbar action to split an editor, it offers to split to the other orientation. This is a fast way to split either to the right or to the bottom.

<video src="../images/userinterface/grid-alt.mp4" title="Video showing Grid Alt Click." autoplay loop controls muted></video>
