---
title: "Getting Started with Data Wrangler in VS Code: Editing mode interface"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/data-wrangler.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Data Wrangler in VS Code: Editing mode interface."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-wrangler.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-wrangler-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-data-wrangler-4.md
---

# Getting Started with Data Wrangler in VS Code

> Source: https://code.visualstudio.com/docs/datascience/data-wrangler.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Data Wrangler in VS Code: Editing mode interface.

## Editing mode interface

Switching to Editing mode enables additional functionality and user interface elements in Data Wrangler. In the following screenshot, we use Data Wrangler to replace the missing values in the last column with the median of that column.

a screenshot showing the different components in the UI for Data Wrangler in Editing mode

1. The Operations panel is where you can search through all of Data Wrangler’s built-in data operations. The operations are organized by category.

2. The Cleaning Steps panel shows a list of all the operations that have been previously applied. It enables the user to undo specific operations or edit the *most recent* operation. Selecting a step will highlight the changes in the data diff view and will show the generated code associated with that operation.

3. The Export Menu lets you export the code back into a Jupyter Notebook or export the data into a new file.

4. When you have an operation selected and are previewing its effects on the data, the grid is overlaid with a data diff view of the changes you made to the data.

5. The Code Preview section shows the Python and Pandas code that Data Wrangler has generated when an operation is selected. It remains empty when no operation is selected. You can edit the generated code, which results in the data grid highlighting the effects on the data.

## Data Wrangler operations

The built-in Data Wrangler operations can be selected from the Operation panel.

a screenshot of the Data Wrangler Operations panel

The following table lists the Data Wrangler operations that are currently supported in the initial release of Data Wrangler. We plan to add more operations in the near future.

## Data Wrangler operations (cont. 1)

| Operation                      | Description                                                                                           |
| ------------------------------ | ----------------------------------------------------------------------------------------------------- |
| Sort                           | Sort column(s) ascending or descending                                                                |
| Filter                         | Filter rows based on one or more conditions                                                           |
| Calculate text length          | Create new column with values equal to the length of each string value in a text column               |
| One-hot encode                 | Split categorical data into a new column for each category                                            |
| Multi-label binarizer          | Split categorical data into a new column for each category using a delimiter                          |
| Create column from formula     | Create a column using a custom Python formula                                                         |
| Change column type             | Change the data type of a column                                                                      |
| Drop column                    | Delete one or more columns                                                                            |
| Select column                  | Choose one or more columns to keep and delete the rest                                                |
| Rename column                  | Rename one or more columns                                                                            |
| Clone column                  | Create a copy of one or more columns                                                                            |
| Drop missing values            | Remove rows with missing values                                                                       |
