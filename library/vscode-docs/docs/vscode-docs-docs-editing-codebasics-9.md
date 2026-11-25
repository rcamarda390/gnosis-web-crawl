---
title: "Basic editing: Folding"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Folding."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-10.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Folding.

## Folding

You can fold regions of source code using the folding icons on the gutter between line numbers and line start. Move the mouse over the gutter and click to fold and unfold regions. Use kbstyle(Shift + Click) on the folding icon to fold or unfold the region and all regions inside.

Folding

You can also use the following actions:

* Fold (kb(editor.fold)) folds the innermost uncollapsed region at the cursor.
* Unfold (kb(editor.unfold)) unfolds the collapsed region at the cursor.
* Toggle Fold (kb(editor.toggleFold)) folds or unfolds the region at the cursor.
* Fold Recursively (kb(editor.foldRecursively)) folds the innermost uncollapsed region at the cursor and all regions inside that region.
* Unfold Recursively (kb(editor.unfoldRecursively)) unfolds the region at the cursor and all regions inside that region.
* Fold All (kb(editor.foldAll)) folds all regions in the editor.
* Unfold All (kb(editor.unfoldAll)) unfolds all regions in the editor.
* Fold Level X (kb(editor.foldLevel2) for level 2) folds all regions of level X, except the region at the current cursor position.
* Fold All Block Comments (kb(editor.foldAllBlockComments)) folds all regions that start with a block comment token.

Folding regions are by default evaluated based on the indentation of lines. A folding region starts when a line has a smaller indent than one or more following lines, and ends when there is a line with the same or smaller indent.

Folding regions can also be computed based on syntax tokens of the editor's configured language. The following languages already provide syntax aware folding: Markdown, HTML, CSS, LESS, SCSS, and JSON.

If you prefer to switch back to indentation-based folding for one (or all) of the languages above, use:

```json
  "[html]": {
    "editor.foldingStrategy": "indentation"
  },
```

Regions can also be defined by markers defined by each language. The following languages currently have markers defined:

## Folding (cont. 1)

Language|Start region|End region
--------|------------|----------
Bat|::#region or REM #region|::#endregion or REM #endregion
C#|#region|#endregion
C/C++|#pragma region|#pragma endregion
CSS/Less/SCSS|/*#region*/|/*#endregion*/
Coffeescript|#region|#endregion
F#|//#region or (#region)|//#endregion or (#endregion)
Java|//#region or //<editor-fold>|//#endregion or //</editor-fold>
Markdown|<!-- #region -->|<!-- #endregion -->
Perl5|#region or =pod|#endregion or =cut
PHP|#region|#endregion
PowerShell|#region|#endregion
Python|#region or # region|#endregion or # endregion
TypeScript/JavaScript|//#region |//#endregion
Visual Basic|#Region|#End Region

To fold and unfold only the regions defined by markers use:

* Fold Marker Regions (kb(editor.foldAllMarkerRegions)) folds all marker regions.
* Unfold Marker Regions (kb(editor.unfoldAllMarkerRegions)) unfolds all marker regions.

## Fold selection

The command Create Manual Folding Ranges from Selection (kb(editor.createFoldingRangeFromSelection)) creates a folding range from the currently selected lines and collapses it. That range is called a manual folding range that goes on top of the ranges computed by folding providers.

Manual folding ranges can be removed with the command Remove Manual Folding Ranges (kb(editor.removeManualFoldingRanges)).

Manual folding ranges are especially useful for cases when there isn't programming language support for folding.
