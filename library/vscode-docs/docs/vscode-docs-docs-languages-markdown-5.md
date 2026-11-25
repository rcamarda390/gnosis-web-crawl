---
title: "Markdown and Visual Studio Code: Markdown preview"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/markdown.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Markdown and Visual Studio Code: Markdown preview."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-6.md
---

# Markdown and Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/markdown.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Markdown and Visual Studio Code: Markdown preview.

## Markdown preview

VS Code supports Markdown files out of the box. You just start writing Markdown text, save the file with the .md extension and then you can toggle the visualization of the editor between the code and the preview of the Markdown file; obviously, you can also open an existing Markdown file and start working with it. To switch between views, press kb(markdown.togglePreview) in the editor. You can view the preview side-by-side (kb(markdown.showPreviewToSide)) with the file you are editing and see changes reflected in real-time as you edit.

Here is an example with a simple file.

Markdown Preview

>Tip: You can also right-click on the editor Tab and select Open Preview (kb(markdown.togglePreview)) or use the Command Palette (kb(workbench.action.showCommands)) to run the Markdown: Open Preview to the Side command (kb(markdown.showPreviewToSide)).

## Dynamic previews and preview locking

By default, Markdown previews automatically update to preview the currently active Markdown file:

<video src="images/Markdown/md-dynamic-preview.mp4" title="Video showing The preview automatically switching to preview the current Markdown document." autoplay loop controls muted></video>

You can lock a Markdown preview using the Markdown: Toggle Preview Locking command to keep it locked to its current Markdown document. Locked previews are indicated by \[Preview] in the title:

A locked Markdown preview

>Note: The Markdown: Toggle Preview Locking command is available only if Markdown preview is the active Tab.

## Editor and preview synchronization

VS Code automatically synchronizes the Markdown editor and the preview panes. Scroll the Markdown preview and the editor is scrolled to match the preview's viewport. Scroll the Markdown editor and the preview is scrolled to match its viewport:

<video src="images/Markdown/preview-scroll-sync.mp4" title="Video showing Markdown Preview editor selection scroll sync." autoplay loop controls muted></video>

You can disable scroll synchronization using the setting(markdown.preview.scrollPreviewWithEditor) and setting(markdown.preview.scrollEditorWithPreview) [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

The currently selected line in the editor is indicated in the Markdown preview by a light gray bar in the left margin:

Markdown Preview editor line marker

Additionally, double-clicking an element in the Markdown preview will automatically open the editor for the file and scroll to the line nearest the clicked element.

<video src="images/Markdown/double-click-preview-switch.mp4" title="Video showing Markdown Preview double click switches to editor." autoplay loop controls muted></video>
