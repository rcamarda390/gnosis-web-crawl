---
title: "Commands: Creating a user facing command"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/command.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Commands: Creating a user facing command."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command-4.md
---

# Commands

> Source: https://code.visualstudio.com/api/extension-guides/command.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Commands: Creating a user facing command.

## Creating a user facing command

vscode.commands.registerCommand only binds a command ID to a handler function. To expose this command in the Command Palette so it is discoverable by users, you also need a corresponding command contribution in your extension's package.json:

```json
{
  "contributes": {
    "commands": [
      {
        "command": "myExtension.sayHello",
        "title": "Say Hello"
      }
    ]
  }
}
```

The commands contribution tells VS Code that your extension provides a given command and should be activated when that command is invoked, and also lets you control how the command is displayed in the UI. Make sure to follow the command naming conventions when creating commands.

The contributed command in the Command Palette

Now when a user first invokes the myExtension.sayHello command from the Command Palette or through a keybinding, the extension will be activated and registerCommand will bind myExtension.sayHello to the proper handler.

> Note: Extensions targeting VS Code versions prior to 1.74.0 must explicitly register an onCommand activationEvent for all user facing commands so that the extension activates and registerCommand executes:
> ```json
> {
>   "activationEvents": ["onCommand:myExtension.sayHello"]
> }
> ```

You do not need an onCommand activation event for internal commands but you must define them for any commands that:

- Can be invoked using the Command Palette.
- Can be invoked using a keybinding.
- Can be invoked through the VS Code UI, such as through the editor title bar.
- Is intended as an API for other extensions to consume.

## Controlling when a command shows up in the Command Palette

By default, all user facing commands contributed through the commands section of the package.json show up in the Command Palette. However, many commands are only relevant in certain circumstances, such as when there is an active text editor of a given language or when the user has a certain configuration option set.

The [menus.commandPalette](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) contribution point lets you restrict when a command should show in the Command Palette. It takes the ID of the target command and a [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) that controls when the command is shown:

```json
{
  "contributes": {
    "menus": {
      "commandPalette": [
        {
          "command": "myExtension.sayHello",
          "when": "editorLangId == markdown"
        }
      ]
    }
  }
}
```

Now the myExtension.sayHello command will only show up in the Command Palette when the user is in a Markdown file.

## Enablement of commands

Commands support enablement via an enablement property - its value is a [when-clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md). Enablement applies to all menus and to registered keybindings.

> Note: There is semantic overlap between enablement and the when condition of menu items. The latter is used to prevent menus full of disabled items. For example, a command that analyzes a JavaScript regular expression should show when the file is JavaScript and be enabled only when the cursor is over a regular expression. The when clause prevents clutter, by not showing the command for all other language files. Preventing cluttered menus is highly recommended.

Last, menus showing commands, like the Command Palette or context menus, implement different ways of dealing with enablement. Editor and explorer context menus render enablement/disablement items while the Command Palette filters them.
