---
title: "Basic editing: Seed search string from selection"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: Seed search string from selection."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-5.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: Seed search string from selection.

## Seed search string from selection

When the Find control is opened, it will automatically populate the selected text in the editor into the find input box. If the selection is empty, the word under the cursor will be inserted into the input box instead.

<video src="images/codebasics/seed-search-string-from-selection.mp4" title="Video showing Seed Search String From Selection." autoplay loop controls muted></video>

This feature can be turned off by setting setting(editor.find.seedSearchStringFromSelection) to "never".

## Find in selection

By default, the find operations are run on the entire file in the editor. To limit the search to the text selection, select the Find in Selection icon on the Find control or press kb(toggleFindInSelection).

<video src="images/codebasics/find-in-selection.mp4" title="Video showing Find In Selection." autoplay loop controls muted></video>

If you want it to be the default behavior of the Find control, you can set setting(editor.find.autoFindInSelection) to always, or to multiline, if you want it to be run on selected text only when multiple lines of content are selected.

## Advanced find and replace options

For more advanced scenarios, the Find and Replace control has the following options:

* Find control:

  * Match Case
  * Match Whole Word
  * Regular Expression

* Replace control:

  * Preserve case

Advanced Find and Replace Options

## Multiline support and Find control resizing

You can search multiple line text by pasting the text into the Find input box and Replace input box. Pressing kbstyle(Ctrl+Enter) inserts a new line in the input box.

<video src="images/codebasics/multiple-line-support.mp4" title="Video showing Multiple Line Support." autoplay loop controls muted></video>

While searching long text, the default size of the Find control might be too small. You can drag the left sash to enlarge the Find control or double-click the left sash to maximize it or shrink it to its default size.

<video src="images/codebasics/resize-find-widget.mp4" title="Video showing Resize Find control." autoplay loop controls muted></video>

## Search across files

VS Code allows you to quickly search over all files in the currently opened folder.  Press kb(workbench.view.search) and enter your search term. Search results are grouped into files containing the search term, with an indication of the hits in each file and its location. Expand a file to see a preview of all of the hits within that file. Then single-click on one of the hits to view it in the editor.

A simple text search across files

> [!TIP]
> VS Code also supports regular expression searching in the search box.

You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press kb(workbench.action.search.toggleQueryDetails)). This shows additional fields to configure the search.

> [!TIP]
> You can use Quick Search to quickly find text across all files in the currently opened folder. Open the Command Palette (kb(workbench.action.showCommands)) and enter the Search: Quick Search command.
