---
title: "R in Visual Studio Code: Workspace viewer"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/r.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use R in Visual Studio Code: Workspace viewer."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-r.md
---

# R in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/r.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use R in Visual Studio Code: Workspace viewer.

## Workspace viewer

The workspace viewer is located in the side bar in VS Code and contains the packages in use and global variables in the active R session. Select the R icon in the Activity bar and the workspace viewer and help pages viewer will show up. It is a convenient way to view the R workspace, preview existing R objects, find help topics, and read help pages interactively.

<video src="images/r/workspace-viewer.mp4" title="Video showing Workspace Viewer." autoplay loop controls muted></video>

Besides the workspace viewer, there is also a data viewer, a plot viewer, and a widget viewer. Read [Interactive viewers](https://github.com/REditorSupport/vscode-R/wiki/Interactive-viewers) for more details.

## Debugging

The R debugging capabilities are provided by [R Debugger](https://marketplace.visualstudio.com/items?itemName=RDebugger.r-debugger) extension. It supports debugging R code or an R project by launching a new R process or attaching to a running one.

When a breakpoint is hit, you can view or alter the variables of the currently selected stack frame, or evaluate an expression in the debug console in the stack frame.

Read the project [README](https://github.com/ManuelHentschel/VSCode-R-Debugger) for more details.

## Next steps

This overview is a quick introduction to the R extension for VS Code. Read the extension [README](https://github.com/REditorSupport/vscode-R#features) for a detailed list of features.

If you have any issues, suggestions or feature requests, please feel free to open an issue at the [GitHub repo](https://github.com/REditorSupport/vscode-R/issues).

If you'd like to learn more about VS Code, try these topics:

* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - A quick introduction to the basics of the VS Code editor.
* [Install an Extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) - Learn about other extensions are available in the [Marketplace](https://marketplace.visualstudio.com/vscode).
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
