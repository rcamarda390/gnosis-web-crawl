---
title: "Emmet in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/emmet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Emmet in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-2.md
---

# Emmet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/emmet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Emmet in Visual Studio Code.

Support for [Emmet](https://emmet.io/) snippets and expansion is built right into Visual Studio Code, no extension required. [Emmet 2.0](https://code.visualstudio.com/blogs/2017/08/07/emmet) has support for the majority of the [Emmet Actions](https://docs.emmet.io/actions/) including expanding [Emmet abbreviations and snippets](https://docs.emmet.io/cheat-sheet/).

## How to expand Emmet abbreviations and snippets

Emmet abbreviation and snippet expansions are enabled by default in html, haml, pug, slim, jsx, xml, xsl, css, scss, sass, less and stylus files, as well as any language that inherits from any of the above like handlebars and php.

<video src="images/emmet/emmet.mp4" title="Video showing Emmet in suggestion/auto-completion list." autoplay loop controls muted></video>

When you start typing an Emmet abbreviation, you will see the abbreviation displayed in the suggestion list. If you have the suggestion documentation fly-out open, you will see a preview of the expansion as you type. If you are in a stylesheet file, the expanded abbreviation shows up in the suggestion list sorted among the other CSS suggestions.

### Using Tab for Emmet expansions

If you want to use the kbstyle(Tab) key for expanding the Emmet abbreviations, add the following setting:

```json
"emmet.triggerExpansionOnTab": true
```

This setting allows using the kbstyle(Tab) key for indentation when text is not an Emmet abbreviation.

### Emmet when quickSuggestions are disabled

If you have disabled the setting(editor.quickSuggestions) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md), you won't see suggestions as you type. You can still trigger suggestions manually by pressing kb(editor.action.triggerSuggest) and see the preview.

### Disable Emmet in suggestions

If you don't want to see Emmet abbreviations in suggestions at all, then use the following setting:

```json
"emmet.showExpandedAbbreviation": "never"
```

You can still use the command Emmet: Expand Abbreviation to expand your abbreviations. You can also bind any keyboard shortcut to the command id editor.emmet.action.expandAbbreviation as well.

### Emmet suggestion ordering

To ensure Emmet suggestions are always on top in the suggestion list, add the following settings:

```json
"emmet.showSuggestionsAsSnippets": true,
"editor.snippetSuggestions": "top"
```

## Emmet abbreviations in other file types

To enable the Emmet abbreviation expansion in file types where it is not available by default, use the setting(emmet.includeLanguages) setting. Make sure to use [language identifiers](https://code.visualstudio.com/docs/languages/identifiers.md) for both sides of the mapping, with the right side being the language identifier of an Emmet supported language (see the list above).

For example:

```json
"emmet.includeLanguages": {
  "javascript": "javascriptreact",
  "razor": "html",
  "plaintext": "pug"
}
```

Emmet has no knowledge of these new languages, and so there might be Emmet suggestions showing up in non HTML/CSS contexts. To avoid this, you can use the following setting.

```json
"emmet.showExpandedAbbreviation": "inMarkupAndStylesheetFilesOnly"
```

> Note: If you used setting(emmet.syntaxProfiles) previously to map new file types, from VS Code 1.15 onwards you should use the setting setting(emmet.includeLanguages) instead. setting(emmet.syntaxProfiles) is meant for [customizing the final output](https://docs.emmet.io/customization/syntax-profiles) only.

## Emmet with multi-cursors

You can use most of the Emmet actions with multi-cursors as well:

<video src="images/emmet/emmet-multi-cursor.mp4" title="Video showing Emmet with multi cursors." autoplay loop controls muted></video>
