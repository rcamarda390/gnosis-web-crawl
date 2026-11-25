---
title: "Editing Python in Visual Studio Code: Change spelling"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Editing Python in Visual Studio Code: Change spelling."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing-4.md
---

# Editing Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/editing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Editing Python in Visual Studio Code: Change spelling.

## Change spelling

Pylance displays the Change spelling Quick Fix on unresolved variables or missing imports diagnostics when they are likely caused by typos. This Code Action suggests the correct spelling of the symbol, based on the closest matches found in the workspace.

<video src="images/editing/change-spelling-code-action.mp4" title="Video showing Change spelling code action on missing import due to a typo." autoplay loop controls muted></video>

> Note: For user symbols, these Quick Fixes will suggest the imports only from the files where they are defined. Import suggestions from files where the user symbols are external/imported aren't supported.
>
> Also note that for symbols coming from installed packages (typically located under the site-packages folder of your Python environment), only those defined in the package's root folder, such as in its __init__.py file, are suggested by these Quick Fixes. You can customize this behavior for specific packages through the python.analysis.packageIndexDepths setting, but please note it may impact Pylance's performance.

## Refactorings

The Python extension adds the following refactoring functionalities via the Pylance extension: Extract Variable, Extract Method, Rename Module, Move Symbol and Implement All Inherited Abstract Classes. It also supports extensions that implement additional refactoring features, such as Sort Imports.

## Extract Variable

Extracts all similar occurrences of the selected text within the current scope, and replaces it with a new variable.

You can invoke this command by selecting the line of code you wish to extract as a variable. Then select the light-bulb that is displayed next to it.

<video src="images/editing/refactorExtractVar.mp4" title="Video showing Refactoring a variable." autoplay loop controls muted></video>

## Extract Method

Extracts all similar occurrences of the selected expression or block within the current scope, and replaces it with a method call.

You can invoke this command by selecting the lines of code you wish to extract as a method. Then select the light-bulb that is displayed next to it.

<video src="images/editing/refactorExtractMethod.mp4" title="Video showing Refactoring code into a method." autoplay loop controls muted></video>

## Rename Module

After a Python file/module is renamed, Pylance can find all instances that may need to be updated and provide you with a preview of all the changes.

To customize which references need to be updated, you can toggle the checkboxes at the line or from the file level in Refactor Preview. Once you've made your selections, you can select Apply Refactoring or Discard Refactoring.

<video src="images/editing/refactorRenameModule.mp4" title="Video showing Renaming a module." autoplay loop controls muted></video>

## Move Symbol

The Pylance extension offers two Code Actions to simplify the process of moving symbols to different files:

* Move symbol to...: displays a file picker to select the destination file for the symbol to be moved to.
* Move symbol to new file: creates a new file with the symbol name, located in the same directory as the source file where the Code Action was invoked.

You can access these Code Actions by hovering over the symbol you want to move, then selecting the light bulb that appears next to the desired action. Alternatively, you can right-click on the symbol and select Refactor... from the context menu.

<video src="images/editing/move-symbol.mp4" title="Video showing Move Symbol refactoring options." autoplay loop controls muted></video>
