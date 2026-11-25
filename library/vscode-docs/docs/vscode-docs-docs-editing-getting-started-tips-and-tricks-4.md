---
title: "Visual Studio Code tips and tricks: Tune your settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Tune your settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-5.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Tune your settings.

## Tune your settings

By default, VS Code shows the Settings editor to view and edit settings. You can also edit the underlying settings.json file by using the Open User Settings (JSON) command or by changing your default settings editor with the setting(workbench.settings.editor) setting.

Open User Settings settings.json

Keyboard Shortcut: kb(workbench.action.openSettings)

Change the font size of various UI elements

```json
// Main editor
"editor.fontSize": 18,
// Terminal panel
"terminal.integrated.fontSize": 14,
// Output panel
"[Log]": {
    "editor.fontSize": 15
}
```

Change the zoom level

```json
"window.zoomLevel": 5
```

Font ligatures

```json
"editor.fontFamily": "Fira Code",
"editor.fontLigatures": true
```

> Tip: You need to have a font installed that supports font ligatures. [FiraCode](https://github.com/tonsky/FiraCode) is a popular font on the VS Code team.

font ligatures

Align full-width characters

In CJK and mixed-script documents, full-width characters might not align with two cells in a monospace character grid. Set setting(editor.fullwidthCharacterWidth) to twoCells to center each recognized full-width character in exactly two character cells:

```json
"editor.fullwidthCharacterWidth": "twoCells"
```

The default value, font, uses the character width defined by the font. The twoCells value only applies when VS Code detects that the editor font is monospace. It applies to individual full-width characters, but doesn't resize a multi-codepoint sequence, such as an emoji sequence, as a single unit.

Affected lines use DOM rendering instead of GPU rendering. The twoCells value can therefore increase line-rendering cost, especially in CJK-heavy files.

Auto Save

```json
"files.autoSave": "afterDelay"
```

You can also toggle Auto Save from the top-level menu with the File > Auto Save.

Format on save

```json
"editor.formatOnSave": true
```

Format on paste

```json
"editor.formatOnPaste": true
```

Change the size of Tab characters

## Tune your settings (cont. 1)

```json
"editor.tabSize": 4
```

Spaces or Tabs

```json
"editor.insertSpaces": true
```

Render whitespace

```json
"editor.renderWhitespace": "all"
```

Whitespace characters are rendered by default in text selection.

Ignore files / folders

Removes these files / folders from your editor window.

```json
"files.exclude": {
    "somefolder/": true,
    "somefile": true
}
```

Remove these files / folders from search results.

```json
"search.exclude": {
    "someFolder/": true,
    "somefile": true
}
```

Learn about the many [other customizations](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

## Language specific settings

You can scope settings for specific languages by using the language identifier. You can find a list of commonly used language IDs in the [Language Identifiers](https://code.visualstudio.com/docs/languages/identifiers.md) reference.

```json
"[languageid]": {

}
```

> Tip: You can also create language-specific settings with the Configure Language Specific Settings command.
>
> language based settings

## Add JSON validation

JSON validation is enabled by default for many file types. Create your own schema and validation in settings.json:

```json
"json.schemas": [
    {
        "fileMatch": [
            "bower.json"
        ],
        "url": "https://json.schemastore.org/bower"
    }
]
```

or for a schema defined in your workspace:

```json
"json.schemas": [
    {
        "fileMatch": [
            "**/foo.json"
        ],
        "url": "./myschema.json"
    }
]
```

or to use a custom schema:

```json
"json.schemas": [
    {
        "fileMatch": [
            "/.myconfig"
        ],
        "schema": {
            "type": "object",
            "properties": {
                "name" : {
                    "type": "string",
                    "description": "The name of the entry"
                }
            }
        }
    }
]
```

See more in the [JSON](by-subject/vscode-docs/docs/vscode-docs-docs-languages-json.md) documentation.
