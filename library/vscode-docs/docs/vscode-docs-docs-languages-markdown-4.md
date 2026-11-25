---
title: "Markdown and Visual Studio Code: Rename headers and links"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/markdown.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Markdown and Visual Studio Code: Rename headers and links."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-markdown-5.md
---

# Markdown and Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/markdown.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Markdown and Visual Studio Code: Rename headers and links.

## Rename headers and links

Tired of accidentally breaking links when you change a Markdown header? Try using Rename Symbol (kb(editor.action.rename)) instead. After you type the new header name and press kbstyle(Enter), VS Code updates the header and automatically updates all links to that header:

<video src="images/Markdown/rename-header.mp4" title="Video showing Renaming a Markdown header to update all links to it." autoplay loop controls muted></video>

You can also use kb(editor.action.rename) on:

* Headers: # My Header. This updates all links to #my-header.
* External links: [text](http://example.com/page). This updates all places that linked to http://example.com/page
* Internal links: [text](https://code.visualstudio.com/docs/languages/path/to/file.md). This renames the file ./path/to/file.md and also updates all links to it.
* Fragments in links: [text](https://code.visualstudio.com/docs/languages/path/to/file.md#my-header). This renames the header in ./path/to/file.md and also updates all links to it.

## Automatic link updates on file move or rename

With automatic Markdown link updating, VS Code will automatically update Markdown links whenever a linked to file is moved or renamed. You can enable this feature with the setting(markdown.updateLinksOnFileMove.enabled) setting. Valid setting values are:

* never (the default) — Don't try to update links automatically.
* prompt — Confirm before updating links.
* always — Update links automatically without confirmation.

Automatic link updating detects renames of Markdown files, images, and directories. You can enable it for additional file types with setting(markdown.updateLinksOnFileMove.include).

## Markdown Editor

feature(markdown-editor)

The Markdown Editor lets you edit rendered Markdown directly, without switching between the text editor and a separate preview. It is available in regular editor windows and the Agents window.

To open a Markdown file in the experimental editor:

1. Open a .md file.

1. In the breadcrumbs bar, select the editor type dropdown, such as Text Editor.

Screenshot of the editor type dropdown showing the option to select Markdown Editor.

1. Select Markdown Editor.

Alternatively, in the editor title, select More Actions (...) > Reopen Editor With > Markdown Editor. You can also run View: Reopen Editor With... from the Command Palette (kb(workbench.action.showCommands)).

To make the experimental editor the default for Markdown files in the Agents window, see [View and edit Markdown files in the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md).

## Use the Markdown editor

The editor has a toggle to switch between editing and locked modes. In locked mode, the document is read-only and rendered, while in editing mode, you can modify the content directly.

1. If the mode control shows Locked, select it to switch to Editing.

Screenshot of the Markdown editor in Editing mode, showing the mode control set to Editing.

1. Notice how the text at the cursor location is editable and how the Markdown syntax is visible. Place the cursor in the document and type to edit the content directly. Use Markdown syntax to format your content.

Screenshot of a short document in Editing mode, with the cursor in a paragraph, visible Markdown syntax, and the mode control.

1. Save the file as usual. To read without accidentally changing the document, select the mode control to switch back to Locked. The document remains rendered and read-only.

Git change markers in the margin show added, modified, and deleted content as you edit. Undo or revert the corresponding changes to remove the markers.

To copy a code sample without editing it, hover over a rendered fenced code block and select Copy. This copies the complete block.

To return to the raw Markdown source, select Text Editor from the editor type dropdown in the breadcrumbs bar.
