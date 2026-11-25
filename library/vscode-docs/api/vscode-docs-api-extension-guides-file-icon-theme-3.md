---
title: "File Icon Theme: File association (cont. 3)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/file-icon-theme.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use File Icon Theme: File association (cont. 3)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-file-icon-theme-2.md
---

# File Icon Theme

> Source: https://code.visualstudio.com/api/extension-guides/file-icon-theme.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use File Icon Theme: File association (cont. 3).

## File association (cont. 3)

A file extension match is preferred over a language match, but is weaker than a file name match. A match with a parent path segment is preferred over a match without such a segment of the same kind.

file name match with parent > file name match > file extension match with parent > file extension match > language match ...

The light and the highContrast section have the same file association properties as just listed. They allow overriding icons for the corresponding themes.

## Font definitions

The fonts section lets you declare any number of glyph fonts that you want to use.
You can later reference these fonts in the icon definitions. The font declared first will be used as the default if an icon definition does not specify a font id.

Copy the font file into your extension and set the path accordingly.
It is recommended to use [WOFF](https://developer.mozilla.org/docs/Web/Guide/WOFF) fonts.

- Set 'woff' as the format.
- the weight property values are defined [here](https://developer.mozilla.org/docs/Web/CSS/font-weight#Values).
- the style property values are defined [here](https://developer.mozilla.org/docs/Web/CSS/@font-face/font-style#Values).
- the size should be relative to the font size where the icon is used. Therefore, always use percentage.

```json
{
  "fonts": [
    {
      "id": "turtles-font",
      "src": [
        {
          "path": "./turtles.woff",
          "format": "woff"
        }
      ],
      "weight": "normal",
      "style": "normal",
      "size": "150%"
    }
  ],
  "iconDefinitions": {
    "_file": {
      "fontCharacter": "\\E002",
      "fontColor": "#5f8b3b",
      "fontId": "turtles-font"
    }
  }
}
```

## Folder icons in File Icon Themes

File Icon themes can instruct the File Explorer not to show the default folder icon (the rotating triangles or "twisties") when the folder icons are good enough to indicate the expansion state of a folder. This mode is enabled by setting "hidesExplorerArrows":true in the File Icon theme definition file.

## Language default icons

Language contributors can define an icon for the language.

```jsonc
{
  "contributes": {
    "languages": [
      {
        "id": "latex",
        // ...
        "icon": {
          "light": "./icons/latex-light.png",
          "dark": "./icons/latex-dark.png"
        }
      }
    ]
  }
}
```

The icon is used if a file icon theme only has a generic file icon for the language.

Language default icons are only shown if:
- the file icon theme has specific file icons. E.g. Minimal does not have specific file icons and therefore does not use the language default icons
- the file icon theme does not contain an icon for the given language, file extension or file name.
- the file icon theme does not define "showLanguageModeIcons":false

Language default icons are always shown if
- the file icon theme does define "showLanguageModeIcons":true
