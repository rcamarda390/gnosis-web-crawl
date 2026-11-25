---
title: "Debugging TypeScript"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Debugging TypeScript."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging-2.md
---

# Debugging TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Debugging TypeScript.

Visual Studio Code supports TypeScript debugging through its built-in [Node.js debugger](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) and [Edge and Chrome debugger](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-browser-debugging.md).

## JavaScript source map support

TypeScript debugging supports JavaScript source maps. To generate source maps for your TypeScript files, compile with the --sourcemap option or set the sourceMap property in the tsconfig.json file to true.

In-lined source maps (a source map where the content is stored as a data URL instead of a separate file) are also supported, although in-lined source is not yet supported.

For a simple example of source maps in action, see the [TypeScript tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial.md), which shows debugging a simple "Hello World" Node.js application using the following tsconfig.json and VS Code default Node.js debugging configuration.

```json
{
    "compilerOptions": {
        "target": "ES5",
        "module": "CommonJS",
        "outDir": "out",
        "sourceMap": true
    }
}
```

For more advanced debugging scenarios, you can create your own debug configuration launch.json file. To see the default configuration, go to the Run and Debug view (kb(workbench.view.debug)) and select the create a launch.json file link.

This will create a launch.json file in a .vscode folder with default values detected in your project.

```json
{
    // Use IntelliSense to learn about possible attributes.
    // Hover to view descriptions of existing attributes.
    // For more information, visit: https://go.microsoft.com/fwlink/?linkid=830387
    "version": "0.2.0",
    "configurations": [
        {
            "type": "node",
            "request": "launch",
            "name": "Launch Program",
            "program": "${workspaceFolder}/helloworld.ts",
            "preLaunchTask": "tsc: build - tsconfig.json",
            "outFiles": [
                "${workspaceFolder}/out/**/*.js"
            ]
        }
    ]
}
```

VS Code has determined the program to launch, helloworld.ts, included the build as a preLaunchTask, and told the debugger where to find the generated JavaScript files.

## JavaScript source map support (cont. 1)

There is full IntelliSense with suggestions and information for launch.json to help you learn about other debug configuration options. You can also add new debug configurations to launch.json with the Add Configuration button in the lower right.

launch.json IntelliSense

Also see [Node.js Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) for examples and further explanations.

## Mapping the output location

If generated (transpiled) JavaScript files do not live next to their source, you can help the VS Code debugger locate them by setting the outFiles attribute in the launch configuration. Whenever you set a breakpoint in the original source, VS Code tries to find the generated source by searching the files specified by glob patterns in outFiles.
