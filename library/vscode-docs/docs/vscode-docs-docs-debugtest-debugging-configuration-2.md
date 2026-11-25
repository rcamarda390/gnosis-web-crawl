---
title: "Configure debugging in Visual Studio Code: Add a configuration to launch.json"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure debugging in Visual Studio Code: Add a configuration to launch.json."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration-3.md
---

# Configure debugging in Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure debugging in Visual Studio Code: Add a configuration to launch.json.

## Add a configuration to launch.json

To add another configuration to an existing launch.json, use one of these methods:

* Select Add Configuration in the editor, and then select a debugger snippet.
* Place the cursor inside the configurations array and use IntelliSense (kb(editor.action.triggerSuggest)).
* Select the Run > Add Configuration menu item.

## Launch.json attributes

Every launch configuration has these properties:

* type: the debugger to use. For example, the built-in Node.js debugger uses node. Debugger extensions contribute other values.
* request: the connection mode. Most debuggers support launch, attach, or both.
* name: the label shown in the configuration dropdown.

These properties are available for all launch configurations:

* presentation: control the order, group, and hidden state in the configuration dropdown and quick pick. You can also set presentation inside a platform-specific section.
* preLaunchTask: run a task before the debug session starts. Set the value to a task label from .vscode/tasks.json, or use ${defaultBuildTask}.
* postDebugTask: run a task after the debug session ends.
* internalConsoleOptions: control when the Debug Console opens.
* serverReadyAction: perform an action when the application reports that a server is ready. For details, see Automatically open a URI when debugging a server program.

Debugger-specific properties often include:

* program: the executable or file to run.
* args: arguments passed to the application.
* env or envFile: environment variables for the application.
* cwd: the working directory.
* port: the port to use when attaching.
* stopOnEntry: pause when the application starts.
* console: the console to use, such as internalConsole, integratedTerminal, or externalTerminal.

The supported properties and values vary by debugger. After setting type, use IntelliSense (kb(editor.action.triggerSuggest)) to see the schema for that debugger. Hover over red squiggles to view validation errors.

## Generate a launch configuration with AI

As an alternative to editing the configuration yourself, Copilot can inspect your project and suggest one:

1. Open the Chat view with kb(workbench.action.chat.open).

1. Describe the application and how you normally start it. For example:

    ```prompt
    Create a debug configuration for this Express app. Start it with npm run dev.
    ```

    Agents search the workspace for relevant context when needed. Add #codebase to the prompt when you want to explicitly request semantic search across the workspace.

1. Review the suggested properties, apply the configuration to launch.json, and start debugging.

> [!IMPORTANT]
> Verify generated commands, arguments, and environment variables before running the configuration.

## Variable substitution

Use variables in launch.json to avoid hard-coded paths and values. For example:

* ${workspaceFolder}: the path of the workspace folder.
* ${file}: the file in the active editor.
* ${env:Name}: the value of the Name environment variable.

The following configuration passes a workspace-relative path as one argument:

```json
{
    "type": "node",
    "request": "launch",
    "name": "Launch Program",
    "program": "${workspaceFolder}/app.js",
    "cwd": "${workspaceFolder}",
    "args": [
        "--input",
        "${workspaceFolder}/data folder/input.txt"
    ]
}
```

Each element in an array such as args remains one argument after variable substitution, even when the resolved value contains spaces. Do not add escaped quotes around a variable only to handle spaces.

For the full list of variables, see the [Variables reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md).
