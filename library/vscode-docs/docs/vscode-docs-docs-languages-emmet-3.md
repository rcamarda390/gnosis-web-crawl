---
title: "Emmet in Visual Studio Code: HTML Emmet snippets"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/emmet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Emmet in Visual Studio Code: HTML Emmet snippets."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-4.md
---

# Emmet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/emmet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Emmet in Visual Studio Code: HTML Emmet snippets.

## HTML Emmet snippets

HTML custom snippets are applicable to all other markup flavors like haml or pug. When snippet value is an abbreviation and not actual HTML, the appropriate transformations can be applied to get the right output as per the language type.

For example, for an unordered list with a list item, if your snippet value is ul>li, you can use the same snippet in html, haml, pug or slim, but if your snippet value is <ul><li></li></ul>, then it will work only in html files.

If you want a snippet for plain text, then surround the text with {}.

## CSS Emmet snippets

Values for CSS Emmet snippets should be a complete property name and value pair.

CSS custom snippets are applicable to all other stylesheet flavors like scss, less or sass. Therefore, don't include a trailing ; at the end of the snippet value. Emmet will add it as needed based on whether the language requires it.

Do not use : in the snippet name. : is used to separate property name and value when Emmet tries to fuzzy match the abbreviation to one of the snippets.

## Tab stops and cursors in custom snippets

The syntax for tab stops in custom Emmet snippets follows the [Textmate snippets syntax](https://manual.macromates.com/en/snippets).

* Use ${1}, ${2} for tab stops and ${1:placeholder} for tab stops with placeholders.
* Previously, | or ${cursor} was used to denote the cursor location in the custom Emmet snippet. This is no longer supported. Use ${1} instead.

## Emmet configuration

Below are Emmet [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) that you can use to customize your Emmet experience in VS Code.

* setting(emmet.includeLanguages)

  Use this setting to add mapping between the language of your choice and one of the Emmet supported languages to enable Emmet in the former using the syntax of the latter. Make sure to use language IDs for both sides of the mapping.

  For example:

  ```json
  "emmet.includeLanguages": {
    "javascript": "javascriptreact",
    "plaintext": "pug"
  }
  ```

* setting(emmet.excludeLanguages)

  If there is a language where you do not want to see Emmet expansions, add it in this setting which takes an array of language ID strings.

* setting(emmet.syntaxProfiles)

  See [Emmet Customization of output profile](https://docs.emmet.io/customization/syntax-profiles/#create-your-own-profile) to learn how you can customize the output of your HTML abbreviations.

  For example:

  ```json
  "emmet.syntaxProfiles": {
    "html": {
      "attr_quotes": "single"
    },
    "jsx": {
      "self_closing_tag": true
    }
  }
  ```

* setting(emmet.variables)

  Customize variables used by Emmet snippets.

  For example:

  ```json
  "emmet.variables": {
    "lang": "de",
    "charset": "UTF-16"
  }
  ```

* setting(emmet.showExpandedAbbreviation)

  Controls the Emmet suggestions that show up in the suggestion/completion list.

  Setting Value | Description
  ----------- | -------
  never | Never show Emmet abbreviations in the suggestion list for any language.
  inMarkupAndStylesheetFilesOnly | Show Emmet suggestions only for languages that are purely markup and stylesheet based ('html', 'pug', 'slim', 'haml', 'xml', 'xsl', 'css', 'scss', 'sass', 'less', 'stylus').
  always | Show Emmet suggestions in all Emmet supported modes as well as the languages that have a mapping in the setting(emmet.includeLanguages) setting.
