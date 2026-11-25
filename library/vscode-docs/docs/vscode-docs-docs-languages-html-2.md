---
title: "HTML in Visual Studio Code: Formatting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/html.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use HTML in Visual Studio Code: Formatting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-html.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-html-3.md
---

# HTML in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/html.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use HTML in Visual Studio Code: Formatting.

## Formatting

To improve the formatting of your HTML source code, you can use the Format Document command kb(editor.action.formatDocument) to format the entire file or Format Selection kb(editor.action.formatSelection) to just format the selected text.

The HTML formatter is based on [js-beautify](https://www.npmjs.com/package/js-beautify). The formatting options offered by that library are surfaced in the VS Code [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md):

* setting(html.format.wrapLineLength): Maximum amount of characters per line.
* setting(html.format.unformatted): List of tags that shouldn't be reformatted.
* setting(html.format.contentUnformatted): List of tags, comma separated, where the content shouldn't be reformatted.
* setting(html.format.extraLiners): List of tags that should have an extra newline before them.
* setting(html.format.preserveNewLines): Whether existing line breaks before elements should be preserved.
* setting(html.format.maxPreserveNewLines): Maximum number of line breaks to be preserved in one chunk.
* setting(html.format.indentInnerHtml): Indent <head> and <body> sections.
* setting(html.format.wrapAttributes): Wrapping strategy for attributes:
  * auto: Wrap when the line length is exceeded
  * force: Wrap all attributes, except first
  * force-aligned: Wrap all attributes, except first, and align attributes
  * force-expand-multiline: Wrap all attributes
  * aligned-multiple: Wrap when line length is exceeded, align attributes vertically
  * preserve: Preserve wrapping of attributes
  * preserve-aligned: Preserve wrapping of attributes but align
* setting(html.format.wrapAttributesIndentSize): Alignment size when using force aligned and aligned multiple in setting(html.format.wrapAttributes) or null to use the default indent size.
* setting(html.format.templating): Honor django, erb, handlebars and php templating language tags.
* setting(html.format.unformattedContentDelimiter): Keep text content together between this string.

## Formatting (cont. 1)

> [!TIP]
> The formatter doesn't format the tags listed in the setting(html.format.unformatted) and setting(html.format.contentUnformatted) settings. Embedded JavaScript is formatted unless 'script' tags are excluded.

The Marketplace has several alternative formatters to choose from. If you want to use a different formatter, define
"html.format.enable": false in your settings to turn off the built-in formatter.

## Emmet snippets

VS Code supports [Emmet snippet](https://emmet.io/) expansion. Emmet abbreviations are listed along with other suggestions and snippets in the editor auto-completion list.

<video src="images/html/emmetsnippet.mp4" title="Video showing Emmet HTML support built-in." autoplay loop controls muted></video>

> [!TIP]
> See the HTML section of the [Emmet cheat sheet](https://docs.emmet.io/cheat-sheet) for valid abbreviations.

If you'd like to use HTML Emmet abbreviations with other languages, you can associate one of the Emmet modes (such as css, html) with other languages with the setting(emmet.includeLanguages) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). The setting takes a [language identifier](https://code.visualstudio.com/docs/languages/overview.md#language-identifier) and associates it with the language ID of an Emmet supported mode.

For example, to use Emmet HTML abbreviations inside JavaScript:

```json
{
    "emmet.includeLanguages": {
        "javascript": "html"
     }
}
```

We also support [User Defined Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md).

## HTML custom data

You can extend VS Code's HTML support through a declarative [custom data format](https://github.com/microsoft/vscode-html-languageservice/blob/main/docs/customData.md). By setting setting(html.customData) to a list of JSON files following the custom data format, you can enhance VS Code's understanding of new HTML tags, attributes and attribute values. VS Code will then offer language support such as completion & hover information for the provided tags, attributes and attribute values.

You can read more about using custom data in the [vscode-custom-data](https://github.com/microsoft/vscode-custom-data) repository.
