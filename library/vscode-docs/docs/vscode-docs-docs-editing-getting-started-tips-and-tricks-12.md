---
title: "Visual Studio Code tips and tricks: Define keyboard shortcuts for tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Define keyboard shortcuts for tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-11.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Define keyboard shortcuts for tasks.

## Define keyboard shortcuts for tasks

You can define a keyboard shortcut for any task. From the Command Palette (kb(workbench.action.showCommands)), select Preferences: Open Keyboard Shortcuts File, bind the desired shortcut to the workbench.action.tasks.runTask command, and define the Task as args.

For example, to bind kbstyle(Ctrl+H) to the Run tests task, add the following:

```json
{
    "key": "ctrl+h",
    "command": "workbench.action.tasks.runTask",
    "args": "Run tests"
}
```

## Run npm scripts as tasks from the Explorer

From the Explorer view you can open a script in the editor, run it as a task, and launch it with the node debugger (when the script defines a debug option like --inspect-brk). The default action on click is to open the script. To run a script on a single click, set setting(npm.scriptExplorerAction) to run. Use the setting setting(npm.exclude) to exclude scripts in package.json files contained in particular folders.

Filter problems

With the setting setting(npm.enableRunFromFolder), you can enable to run npm scripts from the Explorer view context menu for a folder. The setting enables the command Run NPM Script in Folder... when a folder is selected. The command shows a Quick Pick list of the npm scripts contained in this folder and you can select the script to be executed as a task.

## Portable mode

VS Code has a [Portable mode](by-subject/vscode-docs/docs/vscode-docs-docs-setup-portable.md) which lets you keep settings and data in the same location as your installation, for example, on a USB drive.

## Insiders builds

The Visual Studio Code team uses the Insiders version to test the latest features and bug fixes of VS Code. You can also use the Insiders version by [downloading it here](https://code.visualstudio.com/insiders).

* For Early Adopters - Insiders has the most recent code changes for users and extension authors to try out.
* Frequent Builds - New builds every day with the latest bug fixes and features.
* Side-by-side install - Insiders installs next to the Stable build allowing you to use either independently.
