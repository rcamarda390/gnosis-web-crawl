---
title: "Contribution Points: contributes.localizations"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.localizations."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-13.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-15.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.localizations.

## contributes.localizations

Contribute display language translations for VS Code or other extensions (commonly used in Language Pack extensions).

Here is an example localizations contribution:

```json
{
  "contributes": {
    "localizations": [
      {
        "languageId": "es",
        "languageName": "Spanish",
        "localizedLanguageName": "Español",
        "translations": [
          {
            "id": "vscode",
            "path": "./translations/main.i18n.json"
          }
        ]
      }
    ]
  }
}
```

Each entry in the localizations array supports the following properties:

- languageId - (required) Identifier of the language into which the display strings are translated (for example, "es" or "zh-cn").
- languageName - Name of the language in English.
- localizedLanguageName - Name of the language in the contributed language.
- translations - (required) Array of translation entries associated with the language. Each item requires:
  - id - Identifier of VS Code or the extension that the translation targets. Use "vscode" for VS Code itself, or publisherId.extensionName for an extension.
  - path - Relative path to the JSON file containing the translations for the language.

## contributes.menus

Contribute a menu item for a command to the editor or Explorer. The menu item definition contains the command that should be invoked when selected and the condition under which the item should show. The latter is defined with the when clause, which uses the key bindings [when clause contexts](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md).

A command property indicates which command to run when selecting a menu item. A submenu property indicates which submenu to render in this location.

When declaring a command menu item, an alternative command can also be defined using the alt-property. It will be shown and invoked when pressing kbstyle(Alt) while opening a menu. On Windows and Linux kbstyle(Shift) also does this, which is useful in situations where kbstyle(Alt) would trigger the window menu bar.

Last, a group property defines sorting and grouping of menu items. The navigation group is special as it will always be sorted to the top/beginning of a menu.

> Note that when clauses apply to menus and enablement clauses to commands. The enablement applies to all menus and even keybindings while the when only applies to a single menu.

Currently extension writers can contribute to:
