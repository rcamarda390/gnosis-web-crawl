---
title: "Markdown and Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/markdown.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Markdown and Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-2.md
---

# Markdown and Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/markdown.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Markdown and Visual Studio Code.

Working with Markdown files in Visual Studio Code is simple, straightforward, and fun. Besides VS Code's basic editing, there are a several Markdown-specific features that help you be more productive.

>Note: To help get you started with editing Markdown files, you can use the [Doc Writer profile template](by-subject/vscode-docs/docs/vscode-docs-docs-configure-profiles.md) to install useful extensions (spell checker, Markdown linter) and configure appropriate setting values.

## Document outline

The Outline view is a separate section in the bottom of the File Explorer. When expanded, it shows the symbol tree of the currently active editor. For Markdown files, the symbol tree is the Markdown file's header hierarchy.

Markdown Outline view

The Outline view is a great way to review your document's header structure and outline.

## Snippets for Markdown

VS Code includes some useful snippets that can speed up writing Markdown. This includes snippets for code blocks, images, and more. Press kb(editor.action.triggerSuggest) (Trigger Suggest) while editing to see a list of suggested Markdown snippets. You can also use the dedicated snippet picker by selecting Insert Snippet in the Command Palette.

>Tip: You can add in your own User Defined Snippets for Markdown. Take a look at [User Defined Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) to find out how.

## Go to header in file

Use kb(workbench.action.gotoSymbol) to quickly jump to a header in the current file.

Jumping to a header in a Markdown file

You can browse through all headers in the file or start typing a header name to find just the one you are after. Once you've found the header you what, press kbstyle(Enter) to move your cursor to it. Press kbstyle(Esc) to cancel jumping to the header.

## Go to header in workspace

Use kb(workbench.action.showAllSymbols) to search through headers across all Markdown files in the current workspace.

Jumping to a header across all Markdown files in a workspace

Start typing a header name to filter down the list and find the header you are after.

## Path completions

Path completions help with create links to files and images. These paths are shown automatically by [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) as you type the path of an image or link, and can also be manually requested by using kb(editor.action.triggerSuggest).

Path completions in a Markdown link

Paths starting with / are resolved relative to the current workspace root, while paths staring with ./ or without any prefix are resolved relative to the current file. Path suggestions are automatically shown when you type / or can be manually invoked by using kb(editor.action.triggerSuggest).

Path IntelliSense can also help you link to headers within the current file or within another Markdown file. Start the path with # to see completions for all the headers in the file (depending on your settings, you might need to use kb(editor.action.triggerSuggest) to see these):

Header section suggestions in a Markdown link

You can disable path IntelliSense with "markdown.suggest.paths.enabled": false.
