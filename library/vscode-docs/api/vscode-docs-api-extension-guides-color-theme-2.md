---
title: "Color Theme: Create a new Color Theme"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/color-theme.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Color Theme: Create a new Color Theme."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-color-theme.md
---

# Color Theme

> Source: https://code.visualstudio.com/api/extension-guides/color-theme.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Color Theme: Create a new Color Theme.

## Create a new Color Theme

Once you have tweaked your theme colors using workbench.colorCustomizations and editor.tokenColorCustomizations, it's time to create the actual theme.

1. Generate a theme file using the Developer: Generate Color Theme from Current Settings command from the Command Palette
2. Use VS Code's [Yeoman](https://yeoman.io) extension generator to generate a new theme extension:

   ```bash
   npm install -g yo generator-code
   yo code
   ```

3. If you customized a theme as described above, select 'Start fresh'.

yo code theme

4. Copy the theme file generated from your settings to the new extension.

You can also use an existing TextMate theme by telling the extension generator to import a TextMate theme file (.tmTheme) and package it for use in VS Code. Alternatively, if you have already downloaded the theme, replace the tokenColors section with a link to the .tmTheme file to use.

```json
{
  "type": "dark",
  "colors": {
    "editor.background": "#1e1e1e",
    "editor.foreground": "#d4d4d4",
    "editorIndentGuide.background": "#404040",
    "editorRuler.foreground": "#333333",
    "activityBarBadge.background": "#007acc",
    "sideBarTitle.foreground": "#bbbbbb"
  },
  "tokenColors": "./Diner.tmTheme"
}
```

> Tip: Give your color definition file the -color-theme.json suffix and you will get hovers, code completion, color decorators, and color pickers when editing.

> Tip: [ColorSublime](https://colorsublime.github.io) has hundreds of existing TextMate themes to choose from. Pick a theme you like and copy the Download link to use in the Yeoman generator or into your extension. It will be in a format like "https://raw.githubusercontent.com/Colorsublime/Colorsublime-Themes/master/themes/(name).tmTheme"

## Test a new Color Theme

To try out the new theme, press F5 to launch an Extension Development Host window.

There, open the Color Theme picker with File > Preferences > Theme > Color Theme and you can see your theme in the dropdown list. Arrow up and down to see a live preview of your theme.

select my theme

Changes to the theme file are applied live in the Extension Development Host window.

## Publishing a Theme to the Extension Marketplace

If you'd like to share your new theme with the community, you can publish it to the [Extension Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md). Use the [vsce publishing tool](by-subject/vscode-docs/api/vscode-docs-api-working-with-extensions-publishing-extension.md) to package your theme and publish it to the VS Code Marketplace.

> Tip: To make it easy for users to find your theme, include the word "theme" in the extension description and set the Category to Themes in your package.json.

We also have recommendations on how to make your extension look great on the VS Code Marketplace, see [Marketplace Presentation Tips](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md).

## Adding a new Color ID

Color IDs can also be contributed by extensions through the [color contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md). These colors also appear when using code complete in the workbench.colorCustomizations settings and the color theme definition file. Users can see what colors an extension defines in the [extension contributions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) tab.

## Further reading

- [CSS Tricks - Creating a VS Code theme](https://css-tricks.com/creating-a-vs-code-theme/)
