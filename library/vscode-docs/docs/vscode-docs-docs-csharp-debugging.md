---
title: "Debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-2.md
---

# Debugging

> Source: https://code.visualstudio.com/docs/csharp/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging.

You can debug C# applications in Visual Studio Code using the [Microsoft C#](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csharp) extension.

## Run and Debug

The [C#](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csharp) extension along with [C# Dev Kit](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit) provides multiple ways to run and debug your C# application.

To run and debug without C# Dev Kit, see [Microsoft C# extension's GitHub page](https://aka.ms/vscode/coreclr/debug) for documentation.

## Debug with F5

With the C# Dev Kit extension installed and no debug configurations available to select in the Debug view, you can start debugging your project by having a .cs file opened and then pressing kb(workbench.action.debug.start). The debugger will automatically find your project and start debugging. If you have multiple projects, it will prompt for which project you would like to start debugging.

You can also start a debugging session from the Run and Debug view from the side bar of VS Code. See more at [Debugging in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

Debugging using Run and Debug

## Debug with Solution Explorer

With the C# Dev Kit extension installed, there is a Debug context menu when you right-click on your project in the Solution Explorer.

There are three options:

* Start New Instance - This starts your project with a debugger attached.
* Start without Debugging - This runs your project without a debugger attached.
* Step into New Instance - This starts your project with a debugger attached but stops at the entrypoint of your code.

Debugging using Solution Explorer

## Debug with Command Palette

With the C# Dev Kit extension installed, you can also start debugging from the Command Palette kb(workbench.action.showCommands) by using the Debug: Select and Start Debugging command.

Note: This adds a launch configuration entry to your debug dropdown list.

Debugging using Command Palette

## Debug with dynamic (in-memory) launch configurations

With the C# Dev Kit extension installed, you can create dynamic launch configurations. How you create them depends on whether your project has an existing launch.json file.

#### Existing launch.json

If you have an existing launch.json, you can go to the Debug view, select the dropdown, and select the C# option. This should give you a selection of launch targets that you can add to your dropdown list. After selecting, you can hit kb(workbench.action.debug.start) or Start Debugging with the newly generated configuration.

Add Dynamic C# Configuration

#### No launch.json

If you do not have a launch.json in your project, you can add and access these dynamic configurations in the Show all automatic debug configurations in the Debug view.

Debug with Show all automatic debug configurations

#### Removing dynamic (in-memory) launch configurations

You can remove the generated configurations with Command Palette kb(workbench.action.showCommands) and using the command Debug: Select and Start Debugging.

In the dropdown, it lists all your existing debug configurations. If you hover over the dynamic configurations, a clickable trashcan icon appears on the right. You can select that icon to remove the dynamic configuration.

Remove dynamic configuration

## Debug with editor debug/run buttons

When a .cs file is open in the editor, run and debug options are accessible via the buttons located in the upper-right corner of the editor window. These actions will use the current file to query the project system and determine the associated project to launch.

The two options are:
- <span class="codicon codicon-debug-start"></span> Run project associated with this file: This will launch your program with noDebug: true with the debug adapter.
- <span class="codicon codicon-debug-alt"></span> Debug project associated with this file: This will launch your program under the debugger.

Editor Run or Debug
