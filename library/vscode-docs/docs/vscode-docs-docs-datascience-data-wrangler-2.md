---
title: "Getting Started with Data Wrangler in VS Code: Open Data Wrangler"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/data-wrangler.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Data Wrangler in VS Code: Open Data Wrangler."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-wrangler.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-wrangler-3.md
---

# Getting Started with Data Wrangler in VS Code

> Source: https://code.visualstudio.com/docs/datascience/data-wrangler.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Data Wrangler in VS Code: Open Data Wrangler.

## Open Data Wrangler

Anytime you are in Data Wrangler, you are in a *sandboxed* environment, meaning you are able to safely explore and transform the data. The original dataset is not modified until you explicitly export your changes.

### Launch Data Wrangler from a Jupyter Notebook

There are three ways to launch Data Wrangler from your Jupyter Notebook

a screenshot showing the entry point into Data Wrangler from a notebook

1. In the Jupyter > Variables panel, beside any supported data object, you can see a button to launch Data Wrangler.
2. If you have a Pandas data frame in your notebook, you can now see an Open 'df' in Data Wrangler button (where 'df' is the variable name of your data frame) appear in bottom of the cell after running code that outputs the data frame. This includes 1) df.head(), 2) df.tail(), 3) display(df), 4) print(df), 5) df.
3. In the notebook toolbar, selecting View data brings up a list of every supported data object in your notebook. You can then choose which variable in that list you want to open in Data Wrangler.

### Launch Data Wrangler directly from a file

You can also launch Data Wrangler directly from a local file (such as a .csv). To do so, open any folder in VS Code that contains the file you'd like to open. In the File Explorer view, right-click the file and select Open in Data Wrangler.

a screenshot showing the entry point into Data Wrangler from a file

Data Wrangler currently supports the following filetypes
- .csv/.tsv
- .xls/.xlsx
- .parquet

Depending on the file type, you are able to specify the delimiter and/or sheet of the file.

a screenshot showing the parameters you can set in Data Wrangler when opening directly from a file

You can also set these file types to open with Data Wrangler by default.

## UI tour

Data Wrangler has two modes when working with your data. The details for each mode are explained in the subsequent sections below.

1. Viewing mode: The Viewing mode optimizes the interface for you to quickly view, filter and sort your data. This mode is great for doing initial exploration on the dataset.
2. Editing mode: The Editing mode optimizes the interface for you to apply transformations, cleaning, or modifications to your dataset. As you apply these transformations in the interface, Data Wrangler automatically generates the relevant Pandas code, and this can be exported back into your notebook for reuse.

Note: By default, Data Wrangler opens in the Viewing mode. You can change this behavior in the Settings editor kb(workbench.settings.dataWrangler.startInEditModeForNotebookEntrypoints).

a screenshot of the setting in Visual Studio Code for setting the default mode of Data Wrangler

## Viewing mode interface

a screenshot showing the different components in the UI for Data Wrangler in Viewing mode

1. The Data Summary panel shows detailed summary statistics for your overall dataset or a specific column, if one is selected.

2. You can apply any Data Filters/Sorts on the column from the header menu of the column.

3. Toggle between the Viewing or Editing mode of Data Wrangler to access the built-in data operations.

4.  The Quick Insights header is where you can quickly see valuable information about each column. Depending on the datatype of the column, quick insights shows the distribution of the data or the frequency of datapoints, as well as missing and distinct values.

5. The Data Grid gives you a scrollable pane where you can view your entire dataset.
