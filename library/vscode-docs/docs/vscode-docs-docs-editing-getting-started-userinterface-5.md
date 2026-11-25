---
title: "User interface: File nesting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use User interface: File nesting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface-6.md
---

# User interface

> Source: https://code.visualstudio.com/docs/editing/getting-started/userinterface.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User interface: File nesting.

## File nesting

Instead of hiding derived or companion files, you can nest them underneath a parent file in the Explorer view. File nesting visually groups related files based on their names and collapses them into a "root" file, which reduces clutter in the Explorer while keeping files easily accessible.

Screenshot showing file nesting of the package.json and package-lock.json files.

You can configure file nesting with the following settings:

* setting(explorer.fileNesting.enabled): Controls whether file nesting is enabled. It can be set globally or for a specific workspace.
* setting(explorer.fileNesting.expand): Controls whether nested files are expanded by default.
* setting(explorer.fileNesting.patterns): Configures the nesting rules that determine how files are grouped.

The default patterns include rules for TypeScript and JavaScript projects, such as nesting a matching .js file under its .ts source file. You can customize setting(explorer.fileNesting.patterns) to fit your project's structure:

```json
"explorer.fileNesting.enabled": true,
"explorer.fileNesting.expand": false,
"explorer.fileNesting.patterns": {
  "*.ts": "${capture}.js, ${capture}.d.ts, ${capture}.js.map",
  "*.js": "${capture}.js.map",
  "package.json": "package-lock.json, yarn.lock, pnpm-lock.yaml"
}
```

Nesting patterns support the following tokens:

* ${capture}: Matches whatever string was matched by the * wildcard in the pattern key.
* ${basename}: Matches the parent file's basename (the filename without extension).
* ${extname}: Matches the parent file's extension.
* ${dirname}: Matches the parent file's directory name.

When a nest is collapsed, file operations like copy, cut, drag and drop, and delete apply to the entire nested group as a single unit. When the nest is expanded, selections and operations apply to individual files.

## Multi-selection

You can select multiple files in the Explorer view and Open Editors section to run actions (delete, drag and drop, or open to the side) on multiple items. Hold kbstyle(Ctrl) (kbstyle(Cmd) on macOS) and select individual files, or hold kbstyle(Shift) to select a range of files. If you select two items, you can now also use the context menu Compare Selected command to quickly diff two files.

> [!NOTE]
> In earlier VS Code releases, clicking with the kbstyle(Ctrl) (kbstyle(Cmd) on macOS) key pressed, would open a file in a new editor group to the side. If you still want this behavior, you can use the setting(workbench.list.multiSelectModifier) setting to change multi-selection to use the kbstyle(Alt) key.

```json
"workbench.list.multiSelectModifier": "alt"
```

## Advanced tree navigation

You can filter the files and folders in the Explorer view. With the focus on the Explorer view, press kb(list.find) to open the Find control and type part of the file or folder name you want to match. This navigation feature is available for all tree views in VS Code.

Pressing the Filter button toggles between the two modes: highlighting and filtering. Pressing kbstyle(Down) lets you focus on the first matched element and navigate to subsequent matching elements. In highlighting mode, a badge is shown on folders to indicate that they contain matched files.

Pressing the Fuzzy Match button toggles between exact and fuzzy matching, where you can type a sequence of characters to match any part of the file or folder name.

Filtering files in the File Explorer
