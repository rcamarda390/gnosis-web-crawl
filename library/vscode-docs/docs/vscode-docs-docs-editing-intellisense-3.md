---
title: "IntelliSense: Tab completion"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/intellisense.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use IntelliSense: Tab completion."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense-4.md
---

# IntelliSense

> Source: https://code.visualstudio.com/docs/editing/intellisense.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IntelliSense: Tab completion.

## Tab completion

The editor supports _tab completion_, which inserts the best matching completion when pressing kb(insertBestCompletion). This works regardless of the suggest control showing or not. Also, pressing kb(insertNextSuggestion) after inserting a suggestion inserts the next best suggestion.

<video src="images/intellisense/tabCompletion.mp4" title="Video that shows toggling between suggestions with the Tab key." autoplay loop controls muted></video>

By default, tab completion is disabled. Use the setting(editor.tabCompletion) setting to enable it. These values exist:

* off - (default) Tab completion is disabled.
* on - Tab completion is enabled for all suggestions and repeated invocations insert the next best suggestion.
* onlySnippets - Tab completion only inserts static snippets which prefix match the current line prefix.

## Locality bonus

Sorting of suggestions depends on extension information and on how well they match the current word you are typing. In addition, you can ask the editor to boost suggestions that appear closer to the cursor position, using the setting(editor.suggest.localityBonus) setting.

Sorted By Locality

In the previous screenshot, you can see that count, context, and colocated are sorted based on the scopes in which they appear (loop, function, file).

## Suggestion selection

By default, VS Code pre-selects the first suggestion in the suggestion list. If you'd like different behavior, for example, to always select the most recently used item in the suggestion list, you can use the setting(editor.suggestSelection) setting.

The available setting(editor.suggestSelection) values are:

* first - (default) Always select the top list item.
* recentlyUsed - The previously used item is selected unless a prefix (type to select) selects a different item.
* recentlyUsedByPrefix - Select items based on previous prefixes that have completed those suggestions.

Selecting the most recently used item is very useful as you can quickly insert the same completion multiple times.

"Type to select" means that the current prefix (roughly the text left of the cursor) is used to filter and sort suggestions. When this happens and when its result differs from the result of recentlyUsed, it will be given precedence.

When using the last option, recentlyUsedByPrefix, VS Code remembers which item was selected for a specific prefix (partial text). For example, if you typed co and then selected console, the next time you typed co, the suggestion console would be pre-selected. This lets you quickly map various prefixes to different suggestions, for example co -> console and con -> const.

## Snippets in suggestions

By default, VS Code shows snippets and completion proposals in one control. You can modify the behavior with the setting(editor.snippetSuggestions) setting. To remove snippets from the suggestions control, set the value to "none". If you'd like to see snippets, you can specify the order relative to suggestions; at the top ("top"), at the bottom ("bottom"), or inline ordered alphabetically ("inline"). The default is "inline".

## Keyboard shortcuts

The keyboard shortcuts shown here are the default keyboard shortcuts. To assign a different keyboard shortcut, use the [Keyboard Shortcuts editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md) (kb(workbench.action.openGlobalKeybindings)).

| Command | Keybinding |
| --- | --- |
| editor.action.triggerSuggest | kb(editor.action.triggerSuggest) |
| toggleSuggestionDetails | kb(toggleSuggestionDetails) |
| toggleSuggestionFocus | kb(toggleSuggestionFocus) |

> [!TIP]
> There are many more keyboard shortcuts related to IntelliSense. Open the Default Keyboard Shortcuts (File > Preferences > Keyboard Shortcuts) and search for "suggest".

## Enhance completions with AI

GitHub Copilot provides coding suggestions as you type in your editor. You can also ask Copilot coding-related questions, such as how best to code something, how to fix a bug, or how someone else's code works.

Learn how to get started with [AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md).
