---
title: "Contribution Points: menu example"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: menu example."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-16.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-18.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: menu example.

## menu example

Here's a command menu item:

```json
{
  "contributes": {
    "menus": {
      "editor/title": [
        {
          "when": "resourceLangId == markdown",
          "command": "markdown.showPreview",
          "alt": "markdown.showPreviewToSide",
          "group": "navigation"
        }
      ]
    }
  }
}
```

The resourceLangId == markdown condition matches the language of the editor's resource, so this menu item applies to Markdown source files. It does not identify a Markdown preview webview. To add an action to a webview panel's title, use activeWebviewPanelId; see [Editor title actions in the Webview guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md).

Similarly, here's a command menu item added to a particular view. The example below contributes to an arbitrary view like the terminal:

```json
{
  "contributes": {
    "menus": {
      "view/title": [
        {
          "command": "terminalApi.sendText",
          "when": "view == terminal",
          "group": "navigation"
        }
      ]
    }
  }
}
```

Adding a menu entry to view/title with view == terminal will result in an action in the panel when the terminal is open

Here's a submenu menu item:

```json
{
  "contributes": {
    "menus": {
      "scm/title": [
        {
          "submenu": "git.commit",
          "group": "2_main@1",
          "when": "scmProvider == git"
        }
      ]
    }
  }
}
```

menus extension point example (submenu)

## Context specific visibility of Command Palette menu items

When registering commands in package.json, they will automatically be shown in the Command Palette (kb(workbench.action.showCommands)). To allow more control over command visibility, there is the commandPalette menu item. It allows you to define a when condition to control if a command should be visible in the Command Palette or not.

The snippet below makes the 'Hello World' command only visible in the Command Palette when something is selected in the editor:

```json
{
  "commands": [
    {
      "command": "extension.sayHello",
      "title": "Hello World"
    }
  ],
  "menus": {
    "commandPalette": [
      {
        "command": "extension.sayHello",
        "when": "editorHasSelection"
      }
    ]
  }
}
```

## Sorting of groups

Menu items can be sorted into groups. They are sorted in lexicographical order with the following defaults/rules.
You can add menu items to these groups or add new groups of menu items in between, below, or above.

The editor context menu has these default groups:

- navigation - The navigation group comes first in all cases.
- 1_modification - This group comes next and contains commands that modify your code.
- 9_cutcopypaste - The second last default group with the basic editing commands.
- z_commands - The last default group with an entry to open the Command Palette.

Menu Group Sorting

The explorer context menu has these default groups:

- navigation - Commands related to navigation across VS Code. This group comes first in all cases.
- 2_workspace - Commands related to workspace manipulation.
- 3_compare - Commands related to comparing files in the diff editor.
- 4_search - Commands related to searching in the search view.
- 5_cutcopypaste - Commands related to cutting, copying, and pasting of files.
- 6_copypath - Commands related to copying file paths.
- 7_modification - Commands related to the modification of file.

The editor tab context menu has these default groups:

- 1_close - Commands related to closing editors.
- 3_preview - Commands related to pinning editors.

The editor title menu has these default groups:

- navigation - Commands related to navigating.
- 1_run - Commands related to running and debugging the editor.
- 1_diff - Commands related to working with diff editors.
- 3_open - Commands related to opening editors.
- 5_close - Commands related to closing editors.

navigation and 1_run are shown in the primary editor title area. The other groups are shown in the secondary area - under the ... menu.

The terminal tab context menu has these default groups:
