---
title: "Markdown and Visual Studio Code: Markdown preview in diff view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/markdown.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Markdown and Visual Studio Code: Markdown preview in diff view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-7.md
---

# Markdown and Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/markdown.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Markdown and Visual Studio Code: Markdown preview in diff view.

## Markdown preview in diff view

The Markdown preview can also render diffs, showing the rendered document with changes highlighted instead of the raw Markdown source.

This behavior is opt-in. You can switch a single diff to the preview, or change the default editor used for Markdown diffs.

#### Open a single diff in the Markdown preview

To switch an open Markdown diff (for example, a file opened from the Source Control view) to the rendered preview:

1. With the diff editor active, run View: Reopen Editor With... from the Command Palette (kb(workbench.action.showCommands)).
1. Select Markdown Preview.

To switch back, run View: Reopen Editor With... again and select the default text editor.

#### Set the Markdown preview as the default editor

To make the Markdown preview the default editor for all .md files, including diffs, configure the setting(workbench.editorAssociations) setting:

```json
"workbench.editorAssociations": {
    "*.md": "vscode.markdown.preview.editor"
}
```

With this setting, opening a Markdown file from the Explorer or a Markdown diff from Source Control opens the rendered preview by default. You can still use View: Reopen Editor With... to switch an individual editor back to the text view.

#### Use the Markdown preview only for diffs

To render only Markdown diffs in the preview while keeping regular file opens in the text editor, use the setting(workbench.diffEditorAssociations) setting:

```json
"workbench.diffEditorAssociations": {
    "*.md": "vscode.markdown.preview.editor"
}
```

workbench.diffEditorAssociations takes precedence over workbench.editorAssociations for diff views. You can combine the two settings to make the preview the default for normal file opens while keeping diffs in the text editor:

```json
"workbench.editorAssociations": {
    "*.md": "vscode.markdown.preview.editor"
},
"workbench.diffEditorAssociations": {
    "*.md": "default"
}
```

#### Inline and side-by-side layouts

## Markdown preview in diff view (cont. 1)

Markdown diff previews support both side-by-side and inline layouts, like text diff editors. Switching the layout updates the default for any new Markdown diff editors you open.

In a side-by-side preview, the two editors stay scroll-synced to keep matching content lined up as you scroll. Changed lines are highlighted, and changes within a line are highlighted more strongly to call out the exact word or phrase that was modified.

## Mermaid diagram rendering

VS Code's built-in Markdown preview renders [Mermaid](https://mermaid.js.org) diagrams in mermaid fenced code blocks.

````markdown
```mermaid
flowchart LR
  Sleep[Sleep] --> Wake{Awake?}
  Wake -->|No| Sleep
  Wake -->|Hungry| Snack[Get treat]
  Wake -->|Not in sunbeam| Move[Move to sunbeam]
  Wake -->|Human is typing| Keyboard[Sleep on keyboard]
  Snack --> Sleep
  Move --> Sleep
  Keyboard --> Sleep
```
````

In the rendered preview, you can pan and zoom larger diagrams to inspect them in place. By default, mouse navigation uses kbstyle(Alt) (kbstyle(Option) on macOS): hold it and drag to pan, scroll to zoom, or click the diagram to zoom in. Hold kbstyle(Alt)+kbstyle(Shift) and click to zoom out. You can also use a pinch gesture to zoom without holding kbstyle(Alt).

Hover over or focus the diagram to show controls for toggling pan mode, zooming in, zooming out, and resetting pan and zoom. Open the context menu for a rendered diagram and select Copy Diagram Source to copy its Mermaid source.

## Math formula rendering

VS Code's built-in Markdown preview renders math equations using [KaTeX](https://katex.org/).

Markdown Preview rendering of math formulas with KaTeX

Inline math equations are wrapped in single dollar signs:

```markdown
Inline math: $x^2$
```

You can create a math equation block with double dollar signs:

```markdown
Math block:

$$
\displaystyle
\left( \sum_{k=1}^n a_k b_k \right)^2
\leq
\left( \sum_{k=1}^n a_k^2 \right)
\left( \sum_{k=1}^n b_k^2 \right)
$$
```

You can set "markdown.math.enabled": false to disable the rendering of math formulas in Markdown files.
