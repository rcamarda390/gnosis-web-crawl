---
title: "HTML in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/html.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use HTML in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-html-2.md
---

# HTML in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/html.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use HTML in Visual Studio Code.

Visual Studio Code provides basic support for HTML programming out of the box. There is syntax highlighting, smart completions with IntelliSense, and customizable formatting. VS Code also includes great Emmet support.

## IntelliSense

As you type in HTML, we offer suggestions via HTML IntelliSense. In the image below, you can see a suggested HTML element closure </div> as well as a context specific list of suggested elements.

HTML IntelliSense

Document symbols are also available for HTML, allowing you to quickly navigate to DOM nodes by id and class name.

You can also work with embedded CSS and JavaScript. However, note that script and style includes from other files are not followed, the language support only looks at the content of the HTML file.

You can trigger suggestions at any time by pressing kb(editor.action.triggerSuggest).

You can also control which built-in code completion providers are active. Override these in your user or workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) if you prefer not to see the corresponding suggestions.

```json
// Configures if the built-in HTML language suggests HTML5 tags, properties and values.
"html.suggest.html5": true
```

## Close tags

Tag elements are automatically closed when > of the opening tag is typed.

<video src="images/html/auto-close1.mp4" title="Video showing HTML Close1." autoplay loop controls muted></video>

The matching closing tag is inserted when / of the closing tag is entered.

<video src="images/html/auto-close2.mp4" title="Video showing HTML Close2." autoplay loop controls muted></video>

You can turn off autoclosing tags with the following [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md):

```json
"html.autoClosingTags": false
```

## Auto update tags

When modifying a tag, the linked editing feature automatically updates the matching closing tag. The feature is optional and can be enabled by setting:

```json
"editor.linkedEditing": true
```

## Color picker

The VS Code color picker UI is now available in HTML style sections.

color picker in HTML

It supports configuration of hue, saturation and opacity for the color that is picked up from the editor. It also provides the ability to trigger between different color modes by clicking on the color string at the top of the picker. The picker appears on a hover when you are over a color definition.

## Hover

Move the mouse over HTML tags or embedded styles and JavaScript to get more information on the symbol under the cursor.

HTML Hover

## Validation

The HTML language support performs validation on all embedded JavaScript and CSS.

You can turn that validation off with the following settings:

```json
// Configures if the built-in HTML language support validates embedded scripts.
"html.validate.scripts": true,

// Configures if the built-in HTML language support validates embedded styles.
"html.validate.styles": true
```

## Folding

You can fold regions of source code using the folding icons on the gutter between line numbers and line start. Folding regions are available for all HTML elements for multiline comments in the source code.

Additionally you can use the following region markers to define a folding region:
<!-- #region --> and <!-- #endregion -->

If you prefer to switch to indentation based folding for HTML use:

```json
"[html]": {
    "editor.foldingStrategy": "indentation"
},
```

## Preview HTML files in the Integrated Browser

You can preview HTML files in the [Integrated Browser](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md) inside VS Code.

To open an HTML file in the Integrated Browser, right-click the file in the File Explorer or the editor tab and select Open in Integrated Browser. You can also select the Show Preview icon in the editor title bar when an HTML file is active.

As you modify the HTML file, the preview updates in real time to reflect your changes.
