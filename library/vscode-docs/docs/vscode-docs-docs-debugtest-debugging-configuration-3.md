---
title: "Configure debugging in Visual Studio Code: Platform-specific properties"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure debugging in Visual Studio Code: Platform-specific properties."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration-4.md
---

# Configure debugging in Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure debugging in Visual Studio Code: Platform-specific properties.

## Platform-specific properties

Use windows, linux, or osx sections to override properties for a specific operating system:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "type": "node",
            "request": "launch",
            "name": "Launch Program",
            "program": "${workspaceFolder}/app.js",
            "args": ["scripts/start.js"],
            "windows": {
                "args": ["scripts\\start.js"]
            }
        }
    ]
}
```

Properties in an operating system section override properties at the configuration level. The type property cannot be platform-specific because it determines which debugger runs the configuration, including in remote debugging scenarios.

You can also put presentation in an operating system section to control where the configuration appears on each platform.

## Global launch configuration

To reuse a launch configuration across workspaces, add it to the setting(launch) user setting:

```json
"launch": {
    "version": "0.2.0",
    "configurations": [
        {
            "type": "node",
            "request": "launch",
            "name": "Launch Active File",
            "program": "${file}"
        }
    ]
}
```

Use a workspace launch.json file when a configuration depends on project files, tasks, or shared environment details. Workspace configurations can be versioned with the project and used by other contributors.

For multi-root projects, you can also define [workspace launch configurations](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md).

## Compound launch configurations

A compound starts two or more launch configurations together. Use one for applications with multiple processes, such as a client and a server.

Add a compounds array alongside the configurations array in launch.json:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "type": "node",
            "request": "launch",
            "name": "Server",
            "program": "${workspaceFolder}/server.js"
        },
        {
            "type": "node",
            "request": "launch",
            "name": "Client",
            "program": "${workspaceFolder}/client.js"
        }
    ],
    "compounds": [
        {
            "name": "Server and Client",
            "configurations": ["Server", "Client"],
            "preLaunchTask": "${defaultBuildTask}",
            "stopAll": true
        }
    ]
}
```

The compound appears in the configuration dropdown. When you start it, VS Code runs the optional preLaunchTask and starts the listed configurations in parallel. If stopAll is true, manually stopping one session stops all sessions in the compound.
