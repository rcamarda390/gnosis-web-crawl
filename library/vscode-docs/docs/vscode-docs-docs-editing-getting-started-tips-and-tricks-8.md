---
title: "Visual Studio Code tips and tricks: Code formatting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Code formatting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-9.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Code formatting.

## Code formatting

Currently selected source code: kb(editor.action.formatSelection)

Whole document format: kb(editor.action.formatDocument)

<video src="../images/tips-and-tricks/code_formatting.mp4" title="Video showing code formatting." autoplay loop controls muted></video>

## Code folding

Keyboard Shortcut: kb(editor.fold), kb(editor.unfold) and kb(editor.toggleFold)

<video src="../images/tips-and-tricks/code_folding.mp4" title="Video showing code folding." autoplay loop controls muted></video>

You can also fold/unfold all regions in the editor with Fold All (kb(editor.foldAll)) and Unfold All (kb(editor.unfoldAll)).

You can fold all block comments with Fold All Block Comments (kb(editor.foldAllBlockComments)).

## Select current line

Keyboard Shortcut: kb(expandLineSelection)

## Navigate to beginning and end of file

Keyboard Shortcut: kb(cursorTop) and kb(cursorBottom)

## Open Markdown preview

In a Markdown file, use

Keyboard Shortcut: kb(markdown.togglePreview)

Markdown preview

## Side by side Markdown edit and preview

In a Markdown file, use

Keyboard Shortcut: kb(markdown.showPreviewToSide)

The preview and editor will synchronize with your scrolling in either view.

side by side Markdown preview

## IntelliSense

kb(editor.action.triggerSuggest) to trigger the Suggestions widget.

<video src="../images/tips-and-tricks/intellisense.mp4" title="Video showing intellisense." autoplay loop controls muted></video>

You can view available methods, parameter hints, short documentation, etc.

## Peek

Select a symbol then type kb(editor.action.peekDefinition). Alternatively, you can use the context menu.

<video src="../images/tips-and-tricks/peek.mp4" title="Video showing peek." autoplay loop controls muted></video>

## Go to Definition

Select a symbol then type kb(editor.action.revealDefinition). Alternatively, you can use the context menu or kbstyle(Ctrl+click) (kbstyle(Cmd+click) on macOS).

<video src="../images/tips-and-tricks/goto_definition.mp4" title="Video showing go to definition." autoplay loop controls muted></video>

You can go back to your previous location with the Go > Back command or kb(workbench.action.navigateBack).

You can also see the type definition if you press kbstyle(Ctrl) (kbstyle(Cmd) on macOS) when you are hovering over the type.

## Go to References

Select a symbol then type kb(editor.action.goToReferences). Alternatively, you can use the context menu.

<video src="../images/tips-and-tricks/find_all_references.mp4" title="Video showing peek references." autoplay loop controls muted></video>

## Find All References view

Select a symbol then type kb(references-view.findReferences) to open the References view showing all your file's symbols in a dedicated view.

## Rename Symbol

Select a symbol then type kb(editor.action.rename). Alternatively, you can use the context menu.

<video src="../images/tips-and-tricks/rename_symbol.mp4" title="Video showing rename symbol." autoplay loop controls muted></video>

## Search and modify

Besides searching and replacing expressions, you can also search and reuse parts of what was matched, using regular expressions with capturing groups. Enable regular expressions in the search box by clicking the Use Regular Expression .* button (kb(toggleSearchRegex)) and then write a regular expression and use parentheses to define groups. You can then reuse the content matched in each group by using $1, $2, etc. in the Replace field.

search and modify
