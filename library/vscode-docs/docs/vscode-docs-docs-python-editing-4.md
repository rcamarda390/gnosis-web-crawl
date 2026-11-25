---
title: "Editing Python in Visual Studio Code: Implement All Inherited Abstract Classes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/editing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Editing Python in Visual Studio Code: Implement All Inherited Abstract Classes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-editing-5.md
---

# Editing Python in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/editing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Editing Python in Visual Studio Code: Implement All Inherited Abstract Classes.

## Implement All Inherited Abstract Classes

In Python, abstract classes serve as "blueprints" for other classes and help build modular, reusable code by promoting clear structure and requirements for subclasses to adhere to. To define an abstract class in Python, you can create a class that inherits from the ABC class in the abc module, and annotate its methods with the @abstractmethod decorator. Then, you can create new classes that inherit from this abstract class, and define an implementation for the base methods.

Pylance offers a Code Action to simplify the process of creating these classes. When you define a new class that inherits from an abstract one, you can now use the Implement all inherited abstract classes Code Action to automatically implement all abstract methods and properties from the parent class:

<video src="images/editing/implement-inherited-abstract-classes.mp4" title="Video showing Implement inherited abstract classes." autoplay loop controls muted></video>

## Sort Imports

The Python extension supports extensions such as [isort](https://marketplace.visualstudio.com/items?itemName=ms-python.isort) and [Ruff](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff) that implement the Sort Imports functionality. This command consolidates specific imports from the same module into a single import statement,  and organizes import statements in alphabetical order.

You can invoke this by installing an extension that supports sorting imports, then opening the Command Palette (kb(workbench.action.showCommands)) and running Organize Imports.

> Tip: you can assign a keyboard shortcut to the editor.action.organizeImports command.

<video src="images/editing/sortImports.mp4" title="Video showing Sorting import statements." autoplay loop controls muted></video>

## Troubleshooting

For help with common IntelliSense and Python editing issues, check the table below:

| Problem | Cause | Solution |
| --- | --- | ---|
| Pylance is only offering top-level symbol options when adding imports. | By default, only top-level modules are indexed (depth=1). <br>For example, you may see import matplotlib as a suggestion, but not import matplotlib.pyplot by default. | Try increasing the depth to which Pylance can index your installed libraries through the python.analysis.packageIndexDepths. Check [code analysis settings](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md). |
| Pylance is not automatically adding missing imports | The auto import completion setting may be disabled. | Check the [Enable Auto Imports section](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md). |
| Auto imports are enabled but Pylance is not automatically importing symbols defined in other files in the workspace. | User defined symbols (those not coming from installed packages or libraries) are only automatically imported if they have already been used in files opened in the editor.<br> Otherwise, they will only be available through the [add imports Quick Fix](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md). |  Use the add imports Quick Fix, or make sure to open the relevant files in your workspace first.  |
| Pylance seems slow or is consuming too much memory when working on a large workspace. | Pylance analysis is done on all files present in a given workspace.  | If there are subfolders you know can be excluded from Pylance's analysis, you can add their paths to the python.analysis.exclude setting. Alternatively, you can try setting python.analysis.indexing to false to disable Pylance's indexer (Note: this will also impact the experience of completions and auto imports. Learn more about indexing in [code analysis settings](by-subject/vscode-docs/docs/vscode-docs-docs-python-settings-reference.md)).  |

## Troubleshooting (cont. 1)

| Problem | Cause | Solution |
| --- | --- | ---|
| You are unable to install a custom module into your Python project. | The custom module is located in a non-standard location (not installed using pip). | Add the location to the python.autoComplete.extraPaths setting and restart VS Code. |
