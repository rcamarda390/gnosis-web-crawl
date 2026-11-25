---
title: "Refactoring: Refactoring actions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/refactoring.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Refactoring: Refactoring actions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-refactoring-3.md
---

# Refactoring

> Source: https://code.visualstudio.com/docs/editing/refactoring.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Refactoring: Refactoring actions.

## Refactoring actions

### Extract Method

Select the source code you'd like to extract and then select the light bulb in the gutter or press (kb(editor.action.quickFix)) to see available refactorings. Source code fragments can be extracted into a new method, or into a new function at various different scopes. During the extract refactoring, you are prompted to provide a meaningful name.

### Extract Variable

The TypeScript language service provides Extract to const refactoring to create a new local variable for the currently selected expression:

<video src="images/refactoring/ts-extract-local.mp4" title="Video showing Extract local." autoplay loop controls muted></video>

When working with classes, you can also extract a value to a new property.

### Rename symbol

Renaming is a common operation related to refactoring source code, and VS Code has a separate Rename Symbol command (kb(editor.action.rename)). Some languages support renaming a symbol across files. Press kb(editor.action.rename), type the new desired name, and press kbstyle(Enter). All instances of the symbol across all files will be renamed.

Rename

## Refactor Preview

When you apply a refactoring, the changes are directly implemented to your code. In the Refactor Preview panel, you can preview the changes that will be applied by a refactoring operation.

To open the Refactor Preview panel, open the Code Actions control, hover over a refactoring, and then press kb(previewSelectedCodeAction).

<video src="images/refactoring/refactor-preview-launch.mp4" title="Video showing launching the Refactor Preview panel by pressing CtrlCmd + Enter on the Code Actions control." autoplay loop controls muted></video>

You can select any of the changes in the Refactor Preview panel to get a diff view of the changes that are a result of the refactoring operation.

Screenshot of the Refactor Preview panel that shows an 'Extract to' refactoring that results in two changes

Use the Accept or Discard controls to apply or cancel the proposed refactoring changes.

Optionally, you can partially apply the refactoring changes by deselecting some of the proposed changes in the Refactor Preview panel.

Screenshot of the Refactor Preview panel that shows how to partially apply changes by deselecting specific changes.
