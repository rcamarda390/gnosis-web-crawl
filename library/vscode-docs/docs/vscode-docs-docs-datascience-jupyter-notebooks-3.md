---
title: "Jupyter Notebooks in VS Code: Add additional code cells"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Jupyter Notebooks in VS Code: Add additional code cells."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-notebooks-4.md
---

# Jupyter Notebooks in VS Code

> Source: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Jupyter Notebooks in VS Code: Add additional code cells.

## Add additional code cells

You can add code cells using the main toolbar, a cell's add cell toolbar (visible with hover), and through keyboard commands.

Add code cells

To add a new cell below the currently selected cell, use the plus icon in the main toolbar or a cell's hover toolbar.

When a code cell is in command mode, use the kbstyle(A) key to add a cell above and the kbstyle(B) key to add a cell below the selected cell.

## Select a code cell

You can change a selected code cell using the mouse or the up/down arrow keys on the keyboard. When a code cell is in command mode, you can also use the kbstyle(J) key (down) and kbstyle(K) key (up).

## Select multiple code cells

To select multiple cells, start with one cell in selected mode. A filled background indicates selected cells. To select consecutive cells, hold down the kbstyle(Shift) key and click the last cell you want to select. To select any group of cells, hold down the kbstyle(Ctrl) key and click the cells you'd like to add to your selection.

Multiselected cells

## Move a code cell

You can move cells up or down within a notebook via dragging and dropping. For code cells, the drag and drop area is to the left of the cell editor as indicated below. For rendered Markdown cells, you may click anywhere to drag and drop cells.

Move a code cell

To move multiple cells, you can use the same drag and drop areas in any cell included in the selection.

The keyboard shortcut kbstyle(Alt+Arrow) also moves one or multiple selected cells.

## Delete a code cell

To delete code, you can use the Delete icon in the code cell toolbar. When the selected code cell is in command mode, you can use the keyboard shortcut kbstyle(dd).

Delete a code cell

## Undo your last change

You can use the kbstyle(z) key to undo your previous change, for example, if you've made an accidental edit, you can undo it to the previous correct state, or if you've deleted a cell accidentally, you can recover it.

## Switch between code and Markdown

The Notebook Editor allows you to easily change code cells between Markdown and code. Selecting the language picker in the bottom right of a cell will allow you to switch between Markdown and, if applicable, any other language supported by the selected kernel.

Change language

You can also use the keyboard to change the cell type. When a cell is selected and in command mode, the kbstyle(M) key switches the cell type to Markdown and the kbstyle(Y) key switches the cell type to code.

Once Markdown is set, you can enter Markdown formatted content to the code cell.

Raw Markdown displayed in code cell

To render Markdown cells, you can select the check mark in the cell toolbar, or use the keyboard shortcuts kbstyle(Ctrl+Enter) and kbstyle(Shift+Enter).

How to render Markdown

Rendered Markdown displayed in code cell

## Clear output or restart/interrupt the kernel

If you'd like to clear all code cell outputs or restart/interrupt the kernel, you can accomplish that using the main Notebook Editor toolbar.

Notebook Toolbar

## Enable/disable line numbers

When you are in command mode, you can enable or disable line numbering within a single code cell by using the kbstyle(L) key.

Line numbers enabled in code cell

To toggle line numbering for the entire notebook, use kbstyle(Shift+L) when in command mode on any cell.

Line numbers enabled for notebook

## Table of Contents

To navigate through your notebook, open the File Explorer in the Activity Bar. Then open the Outline tab in the Side Bar.

Table of contents

You can use the filter control in the Outline view to include Markdown headers, code cells, and code cell symbols. The filters correspond to the following settings:

- notebook.outline.showMarkdownHeadersOnly
- notebook.outline.showCodeCells
- notebook.outline.showCodeCellSymbols

<video src="images/jupyter/notebook-outline-filters.mp4" title="Notebook Outline filter controls." autoplay loop controls muted></video>

> Note: By default, the outline will only show Markdown. To show code cells, enable the following setting:  Notebook > Outline: Show Code Cells.
