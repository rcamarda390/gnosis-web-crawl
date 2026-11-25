---
title: "Keyboard shortcuts for Visual Studio Code: Command arguments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/keybindings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Keyboard shortcuts for Visual Studio Code: Command arguments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings-5.md
---

# Keyboard shortcuts for Visual Studio Code

> Source: https://code.visualstudio.com/docs/configure/keybindings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Keyboard shortcuts for Visual Studio Code: Command arguments.

## Command arguments

You can invoke a command with arguments. This is useful if you often perform the same operation on a specific file or folder. You can add a custom keyboard shortcut to do exactly what you want.

The following is an example overriding the kbstyle(Enter) key to print some text:

```json
  { "key": "enter", "command": "type",
                    "args": { "text": "Hello World" },
                    "when": "editorTextFocus" }
```

The type command will receive {"text": "Hello World"} as its first argument, and add "Hello World" to the file instead of producing the default command.

For more information on commands that take arguments, refer to [Built-in Commands](by-subject/vscode-docs/api/vscode-docs-api-references-commands.md).

### Run a specific document formatter

If you have multiple formatter extensions installed, you can create a keyboard shortcut that runs a specific formatter directly without changing your default formatter. Set the command to editor.action.formatDocument.multiple and pass the formatter extension identifier in the formatter argument:

```json
{
  "key": "ctrl+alt+f",
  "command": "editor.action.formatDocument.multiple",
  "args": {
    "formatter": "esbenp.prettier-vscode"
  },
  "when": "editorTextFocus && !editorReadonly"
}
```

Replace esbenp.prettier-vscode with the extension identifier of your formatter. The identifier match is case-insensitive.

Unlike the setting(editor.defaultFormatter) setting, this keyboard shortcut selects the formatter only when you run the shortcut. If you omit the formatter argument, the command opens the formatter picker. If the specified formatter isn't available for the active document, the command doesn't format the document.

## Running multiple commands

A keyboard shortcut can be configured to run multiple commands sequentially by using the command runCommands.

* Run several commands without arguments:

  The following example copies the current line down, marks the current line as a comment, and moves the cursor to the copied line.

  ```json
  {
    "key": "ctrl+alt+c",
    "command": "runCommands",
    "args": {
      "commands": [
        "editor.action.copyLinesDownAction",
        "cursorUp",
        "editor.action.addCommentLine",
        "cursorDown"
      ]
    }
  },
  ```

* To pass arguments to commands:

  This example creates a new untitled TypeScript file and inserts a custom snippet.

  ```json
  {
    "key": "ctrl+n",
    "command": "runCommands",
    "args": {
      "commands": [
        {
          "command": "workbench.action.files.newUntitledFile",
          "args": {
            "languageId": "typescript"
          }
        },
        {
          "command": "editor.action.insertSnippet",
          "args": {
            "langId": "typescript",
            "snippet": "class ${1:ClassName} {\n\tconstructor() {\n\t\t$0\n\t}\n}"
          }
        }
      ]
    }
  },
  ```

Note that commands run by runCommands receive the value of "args" as the first argument. In the previous example, workbench.action.files.newUntitledFile receives {"languageId": "typescript" } as its first and only argument.

To pass several arguments, you need to have "args" as an array:

```json
{
  "key": "ctrl+shift+e",
  "command": "runCommands",
  "args": {
    "commands": [
      {
        // command invoked with 2 arguments: vscode.executeCommand("myCommand", "arg1", "arg2")
        "command": "myCommand",
        "args": [
          "arg1",
          "arg2"
        ]
      }
    ]
  }
}
```

To pass an array as the first argument, wrap the array in another array: "args": [ [1, 2, 3] ].
