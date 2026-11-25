---
title: "Editing Python in Visual Studio Code: Enable IntelliSense for custom package locations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Editing Python in Visual Studio Code: Enable IntelliSense for custom package locations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing-3.md
---

# Editing Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/editing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Editing Python in Visual Studio Code: Enable IntelliSense for custom package locations.

## Enable IntelliSense for custom package locations

To enable IntelliSense for packages that are installed in non-standard locations, add those locations to the python.analysis.extraPaths collection in your settings.json file (the default collection is empty). For example, you might have Google App Engine installed in custom locations, specified in app.yaml if you use Flask. In this case, you'd specify those locations as follows:

Windows:

```json
"python.analysis.extraPaths": [
    "C:/Program Files (x86)/Google/google_appengine",
    "C:/Program Files (x86)/Google/google_appengine/lib/flask-0.12"]
```

macOS/Linux:

```json
"python.analysis.extraPaths": [
    "~/.local/lib/Google/google_appengine",
    "~/.local/lib/Google/google_appengine/lib/flask-0.12" ]
```

For the full list of available IntelliSense controls, you can reference the Python extension [code analysis settings](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md) and [autocomplete settings](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md).

You can also customize the general behavior of autocomplete and IntelliSense, even disable the features completely. You can learn more in [Customizing IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md).

## Enhance completions with AI

GitHub Copilot provides coding suggestions as you type in your editor. You can also ask Copilot coding-related questions, such as how best to code something, how to fix a bug, or how someone else's code works.

Learn how to get started with [AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).

## Navigation

While editing, you can right-click different identifiers to take advantage of several convenient commands

- Go to Definition (kb(editor.action.revealDefinition)) jumps from your code into the code that defines an object. This command is helpful when you're working with libraries.

- Peek Definition (kb(editor.action.peekDefinition)), is similar, but displays the definition directly in the editor (making space in the editor window to avoid obscuring any code). Press kbstyle(Escape) to close the Peek window or use the x in the upper right corner.

- Go to Declaration jumps to the point at which the variable or other object is declared in your code.

- Peek Declaration is similar, but displays the declaration directly in the editor. Again, use kbstyle(Escape) or the x in the upper right corner to close the Peek window.

## Add import

When using Pylance, the add import Quick Fix enables you to quickly complete import statements for modules that are installed in your environment. As you start typing a package name in the editor, a Code Action is available to automatically complete the line of source code. Hover over the text (marked with a squiggle) and select the Code Action light bulb. You can then select from the list of potential imports.

Add import code action

This Code Action also recognizes some of the popular abbreviations for the following common Python packages: numpy as np, tensorflow as tf, pandas as pd, matplotlib.pyplot as plt, matplotlib as mpl, math as m, scipi.io as spio, and scipy as sp, panel as pn, and holoviews as hv.

<video src="images/editing/packageAbbreviations.mp4" title="Video showing Common package abbreviations." autoplay loop controls muted></video>

The import suggestions list displays the top 3 high-confidence import options, prioritized based on: most recently used imports, symbols from the same module, symbols from the standard library, symbols from user modules, symbols from third-party packages, and finally sorting by module and symbol name.

## Search for additional import matches

By default, the add import Quick Fix only shows 3 high-confidence import options. If they don't list what you are looking for, you can use the Pylance Search for additional import matches Quick Fix for missing import errors. This Quick Fix displays a quick pick menu that enables you to search for import options that prefix-match the missing import symbol.

<video src="images/editing/search-imports-code-action.mp4" title="Video showing Search for additional import matches Code Action." autoplay loop controls muted></video>
