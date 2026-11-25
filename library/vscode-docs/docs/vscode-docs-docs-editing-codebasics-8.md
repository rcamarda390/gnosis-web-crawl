---
title: "Basic editing: IntelliSense"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/codebasics.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Basic editing: IntelliSense."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics-9.md
---

# Basic editing

> Source: https://code.visualstudio.com/docs/editing/codebasics.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Basic editing: IntelliSense.

## IntelliSense

We'll always offer word completion, but for the rich [languages](https://code.visualstudio.com/docs/languages/overview.md), such as JavaScript, JSON, HTML, CSS, SCSS, Less, C# and TypeScript, we offer a true IntelliSense experience. If a language service knows possible completions, the IntelliSense suggestions will pop up as you type. You can always manually trigger it with kb(editor.action.triggerSuggest).  By default, kbstyle(Tab) or kbstyle(Enter) are the accept keyboard triggers but you can also [customize these keyboard shortcuts](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md).

> [!TIP]
>  The suggestions filtering supports CamelCase, so you can type the uppercase letters in a method name to limit the suggestions. For example, "cra" will quickly bring up "createApplication".

> [!TIP]
> IntelliSense suggestions can be configured via the setting(editor.quickSuggestions) and setting(editor.suggestOnTriggerCharacters) [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

JavaScript and TypeScript developers can take advantage of the [npmjs](https://www.npmjs.com) type declaration (typings) file repository to get IntelliSense for common JavaScript libraries (Node.js, React, Angular). You can find a good explanation on using type declaration files in the [JavaScript language](by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md) topic and the [Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md) tutorial.

Learn more in the [IntelliSense document](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md).

## Formatting

VS Code has great support for source code formatting. The editor has two explicit format actions:

* Format Document (kb(editor.action.formatDocument)) - Format the entire active file.
* Format Selection (kb(editor.action.formatSelection)) - Format the selected text.

You can invoke these from the Command Palette (kb(workbench.action.showCommands)) or the editor context menu.

VS Code has default formatters for JavaScript, TypeScript, JSON, HTML, and CSS. Each language has specific formatting options (for example, setting(html.format.indentInnerHtml)) which you can tune to your preference in your user or workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). You can also disable the default language formatter if you have another extension installed that provides formatting for the same language.

```json
"html.format.enable": false
```

Along with manually invoking code formatting, you can also trigger formatting based on user gestures such as typing, saving or pasting. These are off by default but you can enable these behaviors through the following [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md):

* setting(editor.formatOnType) - Format the line after typing.
* setting(editor.formatOnSave) - Format a file on save.
* setting(editor.formatOnPaste) - Format the pasted content.

> [!NOTE]
> Not all formatters support format on paste as to do so they must support formatting a selection or range of text.

In addition to the default formatters, you can find extensions on the Marketplace to support other languages or formatting tools. There is a Formatters category so you can easily search and find [formatting extensions](https://marketplace.visualstudio.com/search?target=VSCode&category=Formatters&sortBy=Installs). In the Extensions view search box, type 'formatters' or 'category:formatters' to see a filtered list of extensions within VS Code.
