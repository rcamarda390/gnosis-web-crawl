---
title: "Snippets in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Snippets in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets-2.md
---

# Snippets in Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/userdefinedsnippets.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Snippets in Visual Studio Code.

Code snippets are templates that make it easier to enter repeating code patterns, such as loops or conditional-statements.

In Visual Studio Code, snippets appear in IntelliSense (kb(editor.action.triggerSuggest)) mixed with other suggestions, as well as in a dedicated snippet picker (Insert Snippet in the Command Palette). There is also support for tab-completion: Enable it with "editor.tabCompletion": "on", type a snippet prefix (trigger text), and press kb(insertSnippet) to insert a snippet.

The snippet syntax follows the [TextMate snippet syntax](https://manual.macromates.com/en/snippets) with the exceptions of 'interpolated shell code' and the use of \u; both are not supported.

<video src="images/userdefinedsnippets/ajax-snippet.mp4" title="Video showing ajax snippet." autoplay loop controls muted></video>

## Built-in snippets

VS Code has built-in snippets for a number of languages such as: JavaScript, TypeScript, Markdown, and PHP.

builtin javascript snippet

You can see the available snippets for a language by running the Insert Snippet command in the Command Palette to get a list of the snippets for the language of the current file. However, keep in mind that this list also includes user snippets that you have defined, and any snippets provided by extensions you have installed.

## Install snippets from the Marketplace

Many [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) on the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode) include snippets. You can search for extensions that contain snippets in the Extensions view (kb(workbench.view.extensions)) using the @category:"snippets" filter.

Searching for extensions with snippets

If you find an extension you want to use, install it, then restart VS Code and the new snippets will be available.

## Create your own snippets

You can easily define your own snippets without any extension. To create or edit your own snippets, select Configure Snippets under File > Preferences, and then select the language (by [language identifier](https://code.visualstudio.com/docs/languages/identifiers.md)) for which the snippets should appear, or the New Global Snippets file option if they should appear for all languages. VS Code manages the creation and refreshing of the underlying snippets file(s) for you.

snippet dropdown

Snippets files are written in JSON, support C-style comments, and can define an unlimited number of snippets. Snippets support most TextMate syntax for dynamic behavior, intelligently format whitespace based on the insertion context, and allow easy multiline editing.

Below is an example of a for loop snippet for JavaScript:

```json
// in file 'Code/User/snippets/javascript.json'
{
    "For Loop": {
        "prefix": [
          "for",
          "for-const"
        ],
        "body": [
          "for (const ${2:element} of ${1:array}) {",
          "\t$0",
          "}"
        ],
        "description": "A for loop."
    }
}
```

In the example above:

* "For Loop" is the snippet name. It is displayed via IntelliSense if no description is provided.
* prefix defines one or more trigger words that display the snippet in IntelliSense. Substring matching is performed on prefixes, so in this case, "fc" could match "for-const".
* body is one or more lines of content, which will be joined as multiple lines upon insertion. Newlines and embedded tabs will be formatted according to the context in which the snippet is inserted.
* description is an optional description of the snippet displayed by IntelliSense.

## Create your own snippets (cont. 1)

Additionally, the body of the example above has three placeholders (listed in order of traversal): ${1:array}, ${2:element}, and $0. You can quickly jump to the next placeholder with kb(jumpToNextSnippetPlaceholder), at which point you may edit the placeholder or jump to the next one. The string after the colon : (if any) is the default text, for example element in ${2:element}. Placeholder traversal order is ascending by number, starting from one; zero is an optional special case that always comes last, and exits snippet mode with the cursor at the specified position.
