---
title: "Debugging: Debug with launch.json"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debugging: Debug with launch.json."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-3.md
---

# Debugging

> Source: https://code.visualstudio.com/docs/csharp/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debug with launch.json.

## Debug with launch.json

If you are using the C# Dev Kit, we recommend not using this option. However, if you have the need to modify the debug configuration directly, see [Configuring launch.json for C# debugging](https://code.visualstudio.com/docs/csharp/debugger-settings.md).

## Attaching to a process

You can attach to a C# process using with the Command Palette kb(workbench.action.showCommands) and running the Debug: Attach to a .NET 5+ or .NET Core process command.

Attach to a C# process

## Configuration options

There are many options and settings available to configure the debugger. You can use launchSettings.json, VS Code [User Settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) to modify your debug options, or directly modify your launch.json.

## launchSettings.json

If you have launchSettings.json from Visual Studio, you should see your profiles listed using Run from F5 or Run from Command Palette.

Debugging using launchSettings.json

Refer to [Configuring C# debugging](https://code.visualstudio.com/docs/csharp/debugger-settings.md) for more details.

## User settings

If you have settings that you wish to change while using the C# debugger, you can find these options under File > Preferences > Settings (kb(workbench.action.openSettings)) and searching for these options.

## User settings (cont. 1)

* csharp.debug.stopAtEntry - If true, the debugger should stop at the entry point of the target. This option defaults to false.
* csharp.debug.console - When launching console projects, indicates which console the target program should be launched into. Note: This option is only used for the 'dotnet' debug configuration type.
  * internalConsole [Default] - VS Code's Debug Console. This mode allows you to see messages from both the debugger and the target program in one place. Refer to [full documentation](https://code.visualstudio.com/docs/csharp/debugger-settings.md#console-terminal-window) for more details.
  * integratedTerminal - VS Code's integrated terminal.
  * externalTerminal - External terminal that can be configured via user settings.
* csharp.debug.sourceFileMap - Maps build-time paths to local source locations. All instances of build-time path will be replaced with the local source path. <br> &emsp; Example: <br> &emsp; &emsp; {\"<build-path>\":\"<local-source-path>\"}
* csharp.debug.justMyCode - When enabled (the default), the debugger only displays and steps into user code (\"My Code\"), ignoring system code and other code that is optimized or that does not have debugging symbols. [More information](https://code.visualstudio.com/docs/csharp/debugger-settings.md#just-my-code).
* csharp.debug.requireExactSource - Flag to require current source code to match the pdb. This option defaults to true.
* csharp.debug.enableStepFiltering - Flag to enable stepping over Properties and Operators. This option defaults to true.
* csharp.debug.logging.exceptions - Flag to determine whether exception messages should be logged to the output window. This option defaults to true.
* csharp.debug.logging.moduleLoad - Flag to determine whether module load events should be logged to the output window. This option defaults to true.
* csharp.debug.logging.programOutput - Flag to determine whether program output should be logged to the output window when not using an external console. This option defaults to true.
