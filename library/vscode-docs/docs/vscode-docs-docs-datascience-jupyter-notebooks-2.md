---
title: "Jupyter Notebooks in VS Code: Running cells"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Jupyter Notebooks in VS Code: Running cells."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks-3.md
---

# Jupyter Notebooks in VS Code

> Source: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jupyter Notebooks in VS Code: Running cells.

## Running cells

### Run a single code cell

Once your code is added, you can run a cell using the Run icon to the left of the cell and the output will be displayed below the code cell.

Run Jupyter code cell

To run a selected code cell, you can also use keyboard shortcuts in both command and edit mode. kbstyle(Ctrl+Enter) runs the currently selected cell. kbstyle(Shift+Enter) runs the currently selected cell and inserts a new cell immediately below (focus moves to new cell). kbstyle(Alt+Enter) runs the currently selected cell and inserts a new cell immediately below (focus remains on current cell).

### Run multiple code cells

Running multiple code cells can be accomplished in many ways. You can use the double arrow in the main toolbar of the Notebook Editor to run all cells within the Notebook or by selecting Run All, Run All Above, or Run All Below above or below the current code cell.

Run multiple code cells

### Run cells in section

To more easily run related cells in a notebook, you can run cells that are grouped together by a markdown section header with the Run Cells in Section action. This action is available on the notebook Outline view and for Sticky Scroll elements.

Within Sticky Scroll elements, right-click the header of your choice, and run the section via the action in the context menu. Within the Outline view, select the toolbar icon that appears on hover or selection, and then run a single cell or a section of cells via the presented actions.

<video src="images/jupyter/notebook-run-in-section.mp4" title="Run Cells in Section for notebook outline and Sticky Scroll" autoplay loop controls muted></video>

## Save your Jupyter Notebook

You can save your Jupyter Notebook using the keyboard shortcut kbstyle(Ctrl+S) or File > Save.

## Export your Jupyter Notebook

You can export a Jupyter Notebook as a Python file (.py), a PDF, or an HTML file. To export, select ... > Export on the main toolbar. You're then presented with a dropdown of file format options.

Convert Jupyter Notebook to Python file

> Note: For PDF export, you must have [TeX installed](https://nbconvert.readthedocs.io/en/latest/install.html#installing-tex). If you don't, you will be notified that you need to install it when you select the PDF option. Also, be aware that if you have SVG-only output in your Notebook, they will not be displayed in the PDF. To have SVG graphics in a PDF, either ensure that your output includes a non-SVG image format or else you can first export to HTML and then save as PDF using your browser.

## Work with code cells in the Notebook Editor

The Notebook Editor makes it easy to create, edit, and run code cells within your Jupyter Notebook.

## Create a code cell

By default, a blank notebook will have an empty code cell for you to start with and an existing notebook will place one at the bottom. Add your code to the empty code cell to get started.

```python
msg = "Hello world"
print(msg)
```

Simple Jupyter code cell

## Code cell modes

While working with code cells, a cell can be in three states: unselected, command mode, and edit mode. A vertical bar to the left of a code cell and editor border shows the current state of a cell. When no bar is visible, the cell is unselected. When a cell is selected, it can be in command mode or in edit mode.

Unselected Jupyter code cell

In command mode, a solid vertical bar will appear to the left of the cell. The cell can be operated on and accepts keyboard commands.

Code cell in command mode

In edit mode, a solid vertical bar is joined by a border around the cell editor. The cell's contents (code or Markdown) can be modified.

Code cell in edit mode

To switch modes, you can use your keyboard or mouse. On your keyboard, press the kbstyle(Enter) key to move to edit mode or the kbstyle(Esc) key to move to command mode. With your mouse, click the vertical bar to the left of the cell or out of the code/Markdown region in the code cell.
