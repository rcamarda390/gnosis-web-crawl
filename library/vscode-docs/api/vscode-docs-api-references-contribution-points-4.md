---
title: "Contribution Points: contributes.commands"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.commands."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-5.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.commands.

## contributes.commands

Contribute the UI for a command consisting of a title and (optionally) an icon, category, and enabled state. Enablement is expressed with [when clauses](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md). By default, commands show in the Command Palette (kb(workbench.action.showCommands)) but they can also show in other [menus](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md).

Presentation of contributed commands depends on the containing menu. The Command Palette, for
instance, prefixes commands with their category, allowing for easy grouping. However, the
Command Palette doesn't show icons nor disabled commands. The editor context menu, on the other
hand, shows disabled items but doesn't show the category label.

> Note: When a command is invoked (from a key binding, from the Command Palette, any other menu, or programmatically), VS Code will emit an activationEvent onCommand:${command}.

> Note: When using icons from [product icons](by-subject/vscode-docs/api/vscode-docs-api-references-icons-in-labels.md), setting light and dark will disable the icon.
> The correct syntax is "icon": "$(book)"

### command example

```json
{
  "contributes": {
    "commands": [
      {
        "command": "extension.sayHello",
        "title": "Hello World",
        "category": "Hello",
        "icon": {
          "light": "path/to/light/icon.svg",
          "dark": "path/to/dark/icon.svg"
        }
      }
    ]
  }
}
```

See the [Commands Extension Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) to learn more about using commands in VS Code extensions.

commands extension point example

### Command icon specifications

- Size: Icons should be 16x16 with a 1 pixel padding (image is 14x14) and centered.
- Color: Icons should use a single color.
- Format: It is recommended that icons be in SVG, though any image file type is accepted.

command icons

## contributes.configuration

Contribute settings that will be exposed to the user. The user will be able to set these configuration options in the Settings editor or by editing a settings.json file directly.

This section can either be a single object, representing a single category of settings, or an array of objects, representing multiple categories of settings. If there are multiple categories of settings, the Settings editor will show a submenu in the table of contents for that extension, and the title keys will be used for the submenu entry names.

## Configuration example

```json
{
  "contributes": {
    "configuration": {
      "title": "Settings Editor Test Extension",
      "type": "object",
      "properties": {
        "settingsEditorTestExtension.booleanExample": {
          "type": "boolean",
          "default": true,
          "description": "Boolean Example"
        },
        "settingsEditorTestExtension.stringExample": {
          "type": "string",
          "default": "Hello World",
          "description": "String Example"
        }
      }
    }
  }
}
```

configuration extension point example

You can read these values from your extension using vscode.workspace.getConfiguration('myExtension').
