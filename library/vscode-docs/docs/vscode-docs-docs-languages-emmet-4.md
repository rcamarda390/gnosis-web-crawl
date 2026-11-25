---
title: "Emmet in Visual Studio Code: Emmet configuration (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/emmet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Emmet in Visual Studio Code: Emmet configuration (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-5.md
---

# Emmet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/emmet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Emmet in Visual Studio Code: Emmet configuration (cont. 1).

## Emmet configuration (cont. 1)

  Note: In the always mode, the new Emmet implementation is not context aware. For example, if you are editing a JavaScript React file, you will get Emmet suggestions not only when writing markup but also while writing JavaScript.

* setting(emmet.showAbbreviationSuggestions)

  Shows possible emmet abbreviations as suggestions. It is true by default.

  For example, when you type li, you get suggestions for all emmet snippets starting with li like link, link:css , link:favicon etc.
  This is helpful in learning Emmet snippets that you never knew existed unless you knew the [Emmet cheatsheet](https://docs.emmet.io/cheat-sheet/) by heart.

  Not applicable in stylesheets or when setting(emmet.showExpandedAbbreviation) is set to never.

* setting(emmet.extensionsPath)

   Provide the location of the directory that houses the snippets.json file which in turn has your custom snippets.

* setting(emmet.triggerExpansionOnTab)

  Set this to true to enable expanding Emmet abbreviations with kbstyle(Tab) key. We use this setting to provide the appropriate fallback to provide indentation when there is no abbreviation to expand.

* setting(emmet.showSuggestionsAsSnippets)

  If set to true, then Emmet suggestions will be grouped along with other snippets allowing you to order them as per setting(editor.snippetSuggestions) setting. Set this to true and setting(editor.snippetSuggestions) to top, to ensure that Emmet suggestions always show up on top among other suggestions.

* setting(emmet.preferences)

  You can use this setting to customize Emmet as documented in [Emmet Preferences](https://docs.emmet.io/customization/preferences/). The below customizations are currently supported:

## Emmet configuration (cont. 2)

  * css.propertyEnd
  * css.valueSeparator
  * sass.propertyEnd
  * sass.valueSeparator
  * stylus.propertyEnd
  * stylus.valueSeparator
  * css.unitAliases
  * css.intUnit
  * css.floatUnit
  * bem.elementSeparator
  * bem.modifierSeparator
  * filter.commentBefore
  * filter.commentTrigger
  * filter.commentAfter
  * format.noIndentTags
  * format.forceIndentationForTags
  * profile.allowCompactBoolean
  * css.fuzzySearchMinScore

  The format for the filter.commentAfter preference is different and simpler in Emmet 2.0.

  For example, instead of the older format

  ```json
  "emmet.preferences": {
    "filter.commentAfter": "\n<!-- /<%= attr('id', '#') %><%= attr('class', '.') %> -->"
  }
  ```

  you would use

  ```json
  "emmet.preferences": {
    "filter.commentAfter": "\n<!-- /[#ID][.CLASS] -->"
  }
  ```

  If you want support for any of the other preferences as documented in [Emmet Preferences](https://docs.emmet.io/customization/preferences/), please log a [feature request](https://github.com/microsoft/vscode/issues/new).

## Next steps

Emmet is just one of the great web developer features in VS Code.  Read on to find out about:

* [HTML](by-subject/vscode-docs/docs/vscode-docs-docs-languages-html.md) - VS Code supports HTML with IntelliSense, closing tags, and formatting.
* [CSS](by-subject/vscode-docs/docs/vscode-docs-docs-languages-css.md) - We offer rich support for CSS, SCSS and Less.

## Custom tags do not get expanded in the suggestion list

Custom tags when used in an expression like MyTag>YourTag or MyTag.someclass do show up in the suggestion list. But when these are used on their own like MyTag, they do not appear in the suggestion list. This is designed so to avoid noise in the suggestion list as every word is a potential custom tag.

Add the following setting to enable expanding of Emmet abbreviations using tab which will expand custom tags in all cases.

```json
"emmet.triggerExpansionOnTab": true
```

## My HTML snippets ending with + do not work

HTML snippets ending with + like select+ and ul+ from the [Emmet cheatsheet](https://docs.emmet.io/cheat-sheet/) are not supported. This is a known issue in Emmet 2.0 [Issue: emmetio/html-matcher#1](https://github.com/emmetio/html-matcher/issues/1). A workaround is to create your own [custom Emmet snippets](by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md) for such scenarios.
