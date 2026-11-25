---
title: "Tutorial: Get started with Visual Studio Code: View and edit files with the Editor"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Get started with Visual Studio Code: View and edit files with the Editor."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-3.md
---

# Tutorial: Get started with Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Get started with Visual Studio Code: View and edit files with the Editor.

## View and edit files with the Editor

1. Select the Explorer view in the Activity Bar, and then select New File....

Screenshot showing the New File button in the Explorer view.

1. Enter index.html, and then press kbstyle(Enter).

    The new file opens in an Editor in the main area of the window.

Screenshot showing a new file open in the Editor.

1. Type <h1>My recipes</h1>.

    As you type, IntelliSense suggests ways to complete your code. Use kbstyle(Up) and kbstyle(Down) to navigate the suggestions, and use kbstyle(Tab) to insert a selected suggestion.

1. Save the file with kb(workbench.action.files.save).

1. Select New File... again to create style.css, and then create app.js.

    Each file opens in a new Editor tab. You can open multiple editors and view them side by side. Learn more about [side-by-side editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md).

Screenshot showing multiple Editor tabs.

## Access the terminal from the Panel

1. Open the integrated terminal with kb(workbench.action.terminal.toggleTerminal). You can also select View > Terminal.

    You can choose from the shells installed on your computer, such as PowerShell, Command Prompt, or Bash.

Screenshot showing the Terminal in the Panel.

1. Enter the following command to create a file in the workspace.

    ```bash
    echo "Hello, VS Code" > greetings.txt
    ```

    The terminal starts in the root of your workspace by default. Notice that the Explorer view automatically shows the new file.

Screenshot showing the new file in the Explorer view.

1. Select the Launch Profile dropdown to view the available shells and open another terminal.

Screenshot showing the Launch Profile dropdown and available shells.

## Access commands with the Command Palette

1. Open the Command Palette with kb(workbench.action.showCommands). You can also select View > Command Palette.

    The Command Palette provides access to many VS Code commands. Extensions can add more commands.

Screenshot showing the Command Palette.

1. Try these Command Palette modes:

    * Command mode (>): after the > symbol, type move terminal to find commands that move the terminal to a new window.

Screenshot showing commands for moving the terminal in the Command Palette.

    * Quick Open mode: remove the > symbol, and then type a file name to search your workspace. Open Quick Open directly with kb(workbench.action.quickOpen).

Screenshot showing Quick Open in the Command Palette.

    * Symbol search mode (#): replace the > symbol with # to search for symbols such as variables and functions.

> [!TIP]
> The Command Palette uses fuzzy matching. For example, typing odks finds the Open Default Keyboard Shortcuts command.
