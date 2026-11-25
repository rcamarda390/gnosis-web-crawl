---
title: "Extension Anatomy"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/get-started/extension-anatomy.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Extension Anatomy."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-get-started-extension-anatomy-2.md
---

# Extension Anatomy

> Source: https://code.visualstudio.com/api/get-started/extension-anatomy.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Extension Anatomy.

In the last topic, you were able to get a basic extension running. How does it work under the hood?

The Hello World extension does 3 things:

- Registers the [onCommand](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md) [Activation Event](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md): onCommand:helloworld.helloWorld, so the extension becomes activated when user runs the Hello World command.
  > Note: Starting with [VS Code 1.74.0](https://code.visualstudio.com/updates/v1_74.md#implicit-activation-events-for-declared-extension-contributions), commands declared in the commands section of package.json automatically activate the extension when invoked, without requiring an explicit onCommand entry in activationEvents.
- Uses the [contributes.commands](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) [Contribution Point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) to make the command Hello World available in the Command Palette, and bind it to a command ID helloworld.helloWorld.
- Uses the [commands.registerCommand](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) to bind a function to the registered command ID helloworld.helloWorld.

Understanding these three concepts is crucial to writing extensions in VS Code:

- [Activation Events](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md): events upon which your extension becomes active.
- [Contribution Points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md): static declarations that you make in the package.json Extension Manifest to extend VS Code.
- [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md): a set of JavaScript APIs that you can invoke in your extension code.

In general, your extension would use a combination of Contribution Points and VS Code API to extend VS Code's functionality. The [Extension Capabilities Overview](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-overview.md) topic helps you find the right Contribution Point and VS Code API for your extension.

## Extension Anatomy (continued 1)

Let's take a closer look at Hello World sample's source code and see how these concepts apply to it.

## Extension File Structure

```
.
├── .vscode
│   ├── launch.json     // Config for launching and debugging the extension
│   └── tasks.json      // Config for build task that compiles TypeScript
├── .gitignore          // Ignore build output and node_modules
├── README.md           // Readable description of your extension's functionality
├── src
│   └── extension.ts    // Extension source code
├── package.json        // Extension manifest
├── tsconfig.json       // TypeScript configuration
```

You can read more about the configuration files:

- launch.json used to configure VS Code [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md)
- tasks.json for defining VS Code [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md)
- tsconfig.json consult the TypeScript [Handbook](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html)

However, let's focus on package.json and extension.ts, which are essential to understanding the Hello World extension.
