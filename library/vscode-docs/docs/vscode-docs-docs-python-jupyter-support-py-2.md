---
title: "Python Interactive window: Additional commands and keyboard shortcuts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/jupyter-support-py.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Python Interactive window: Additional commands and keyboard shortcuts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-jupyter-support-py-3.md
---

# Python Interactive window

> Source: https://code.visualstudio.com/docs/python/jupyter-support-py.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Python Interactive window: Additional commands and keyboard shortcuts.

## Additional commands and keyboard shortcuts

The following table lists additional commands and keyboard shortcuts supported when working with code cells.

|Command  |Keyboard shortcut  |
|---------|---------|
|Python: Go to Next Cell                  | kbstyle(Ctrl+Alt+])      |
|Python: Go to Previous Cell              | kbstyle(Ctrl+Alt+[)      |
|Python: Extend Selection by Cell Above   | kbstyle(Ctrl+Shift+Alt+[) |
|Python: Extend Selection by Cell Below   | kbstyle(Ctrl+Shift+Alt+]) |
|Python: Move Selected Cells Up           | kbstyle(Ctrl+; U)        |
|Python: Move Selected Cells Down         | kbstyle(Ctrl+; D)        |
|Python: Insert Cell Above                | kbstyle(Ctrl+; A)        |
|Python: Insert Cell Below                | kbstyle(Ctrl+; B)        |
|Python: Insert Cell Below Position       | kbstyle(Ctrl+; S)        |
|Python: Delete Selected Cells            | kbstyle(Ctrl+; X)        |
|Python: Change Cell to Code              | kbstyle(Ctrl+; C)        |
|Python: Change Cell to Markdown          | kbstyle(Ctrl+; M)        |

## Using the Python Interactive window

The Python Interactive window, mentioned in the previous section, can be used as a standalone console with arbitrary code (with or without code cells). To use the window as a console, open it with the Jupyter: Create Interactive Window command from the Command Palette. You can then type in code, using kbstyle(Enter) to go to a new line and kbstyle(Shift+Enter) to run the code.

To use the window with a file, use the Jupyter: Run Current File in Python Interactive Window command from the Command Palette.

### IntelliSense

The Python Interactive window has full IntelliSense – code completions, member lists, quick info for methods, and parameter hints. You can be just as productive typing in the Python Interactive window as you are in the code editor.

<video src="images/jupyter/interactive-window-intellisense.mp4" title="Video showing IntelliSense in the Python Interactive window." autoplay loop controls muted></video>

### Plot Viewer

The Plot Viewer gives you the ability to work more deeply with your plots. In the viewer you can pan, zoom, and navigate plots in the current session. You can also export plots to PDF, SVG, and PNG formats.

Within the Python Interactive window, double-click any plot to open it in the viewer, or select the expand button on the upper left corner of the plot.

<video src="images/jupyter/plot-viewer.mp4" title="Video showing Plot Viewer with the Python Interactive window." autoplay loop controls muted></video>

> Note: The Python Interactive window supports rendering plots created with [matplotlib](https://matplotlib.org/) and [Altair](https://altair-viz.github.io/index.html).

## Variables Explorer and Data Viewer

Within the Python Interactive window, it's possible to view, inspect, and filter the variables within your current Jupyter session. Select the Variables button in the interactive window toolbar to open the Variables explorer after running code and cells, you'll see a list of the current variables, which will automatically update as variables are used in code.

Variables Explorer

For additional information about your variables, you can also double-click on a row or use the Show variable in data viewer button to see a more detailed view of a variable in the Data Viewer. Once open, you can filter the values by searching over the rows.

Data Viewer
