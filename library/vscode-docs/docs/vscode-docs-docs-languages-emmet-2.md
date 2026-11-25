---
title: "Emmet in Visual Studio Code: Using filters"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/emmet.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Emmet in Visual Studio Code: Using filters."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-emmet-3.md
---

# Emmet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/emmet.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Emmet in Visual Studio Code: Using filters.

## Using filters

Filters are special post-processors that modify the expanded abbreviation before it is output to the editor. There are 2 ways to use filters; either globally through the setting(emmet.syntaxProfiles) setting or directly in the current abbreviation.

Below is an example of the first approach using the setting(emmet.syntaxProfiles) setting to apply the bem filter for all the abbreviations in HTML files:

```json
"emmet.syntaxProfiles": {
  "html": {
    "filters": "bem"
  }
}

```

To provide a filter for just the current abbreviation, append the filter to your abbreviation. For example, div#page|c will apply the comment filter to the div#page abbreviation.

## BEM filter (bem)

If you use the Block Element Modifier (BEM) way of writing HTML, then bem filters are very handy for you to use. To learn more about how to use bem filters, read [BEM filter in Emmet](https://docs.emmet.io/filters/bem/).

You can customize this filter by using the bem.elementSeparator and bem.modifierSeparator preferences as documented in [Emmet Preferences](https://docs.emmet.io/customization/preferences/).

## Comment filter (c)

This filter adds comments around important tags. By default, "important tags" are those tags with id and/or class attribute.

For example div>div#page>p.title+p|c will be expanded to:

```xml
<div>
    <div id="page">
        <p class="title"></p>
        <!-- /.title -->
        <p></p>
    </div>
    <!-- /#page -->
</div>
```

You can customize this filter by using the filter.commentTrigger, filter.commentAfter and filter.commentBefore preferences as documented in [Emmet Preferences](https://docs.emmet.io/customization/preferences/).

The format for the filter.commentAfter preference is different in VS Code Emmet 2.0.

For example, instead of:

```json
"emmet.preferences": {
  "filter.commentAfter": "\n<!-- /<%= attr('id', '#') %><%= attr('class', '.') %> -->"
}
```

in VS Code, you would use a simpler:

```json
"emmet.preferences": {
  "filter.commentAfter": "\n<!-- /[#ID][.CLASS] -->"
}
```

## Trim filter (t)

This filter is applicable only when providing abbreviations for the Emmet: Wrap with Abbreviation command. It [removes line markers](https://docs.emmet.io/actions/wrap-with-abbreviation/#removing-list-markers) from wrapped lines.

## Using custom Emmet snippets

Custom Emmet snippets need to be defined in a json file named snippets.json. The setting(emmet.extensionsPath) setting should have the path to the directory containing this file.

Below is an example for the contents of this snippets.json file.

```json
{
    "html": {
        "snippets": {
            "ull": "ul>li[id=${1} class=${2}]*2{ Will work with html, pug, haml and slim }",
            "oll": "<ol><li id=${1} class=${2}> Will only work in html </ol>",
            "ran": "{ Wrap plain text in curly braces }"
        }
    },
    "css": {
        "snippets": {
            "cb": "color: black",
            "bsd": "border: 1px solid ${1:red}",
            "ls": "list-style: ${1}"
        }
    }
}
```

Authoring of Custom Snippets in Emmet 2.0 via the snippets.json file differs from the old way of doing the same in a few ways:

Topic | Old Emmet | Emmet 2.0
------ | -------- | ---------
Snippets vs Abbreviations | Supports both in 2 separate properties called snippets and abbreviations | The 2 have been combined into a single property called snippets. See default [HTML snippets](https://github.com/emmetio/emmet/blob/master/src/snippets/html.json) and [CSS snippets](https://github.com/emmetio/emmet/blob/master/src/snippets/css.json)
CSS snippet names | Can contain : | Do not use : when defining snippet names. It is used to separate property name and value when Emmet tries to fuzzy match the given abbreviation to one of the snippets.
CSS snippet values | Can end with ; | Do not add ; at end of snippet value. Emmet will add the trailing ; based on the file type (css/less/scss vs sass/stylus) or the emmet preference set for css.propertyEnd, sass.propertyEnd, stylus.propertyEnd
Cursor location | ${cursor} or \| can be used | Use only textmate syntax like ${1} for tab stops and cursor locations
