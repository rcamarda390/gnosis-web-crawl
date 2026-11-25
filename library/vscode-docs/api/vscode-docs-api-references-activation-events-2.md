---
title: "Activation Events: onDebug"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/activation-events.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Activation Events: onDebug."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events-3.md
---

# Activation Events

> Source: https://code.visualstudio.com/api/references/activation-events.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Activation Events: onDebug.

## onDebug

This activation event is emitted and interested extensions will be activated before a debug session is started:

```json
"activationEvents": [
    "onDebug"
]
```

These are four more fine-grained onDebug activation events:

### onDebugAdapterProtocolTracker

onDebugAdapterProtocolTracker is emitted whenever a debug session with the specific type is about to be launched and a debug protocol tracker might be needed.

### onDebugDynamicConfigurations

This activation event is emitted just before the provideDebugConfigurations method of the DebugConfigurationProvider is called to provide dynamic debug configurations when the user asks for them, such as through the UI via the "Select and Start Debugging" command.

The presence of this activation event is used as a signal that the extension contributes dynamic debug configurations.

### onDebugInitialConfigurations

This activation event is emitted just before the provideDebugConfigurations method of the DebugConfigurationProvider is called to provide initial debug configurations, such as whenever a launch.json needs to be created.

### onDebugResolve

onDebugResolve:type is fired just before the resolveDebugConfiguration method of the DebugConfigurationProvider for the specified type is called.

Rule of thumb: If activation of a debug extension is lightweight, use onDebug. If it is heavyweight, use onDebugInitialConfigurations and/or onDebugResolve depending on whether the DebugConfigurationProvider implements the corresponding methods provideDebugConfigurations and/or resolveDebugConfiguration. See [Using a DebugConfigurationProvider](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md) for more details on these methods.

## workspaceContains

workspaceContains:path is emitted and interested extensions will be activated whenever a folder is opened and the folder contains at least one file that matches a [glob pattern](https://code.visualstudio.com/docs/editor/glob-patterns).

```json
"activationEvents": [
    "workspaceContains:**/.editorconfig"
]
```

## onFileSystem

onFileSystem:scheme is emitted and interested extensions will be activated whenever a file or folder from a specific _scheme_ is read. This is usually the file-scheme, but with custom file system providers more schemes come into place, e.g ftp or ssh.

```json
"activationEvents": [
    "onFileSystem:sftp"
]
```

## onView

This activation event is emitted and interested extensions will be activated whenever a view of the specified id is expanded in the VS Code sidebar. Built-in views generally do not emit this event. The Timeline view supports onView:timeline to activate [Timeline providers](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-timeline.md).

The activation event below will fire whenever a view with the nodeDependencies id is visible:

```json
"activationEvents": [
    "onView:nodeDependencies"
]
```

> Note: Beginning with VS Code 1.74.0, views contributed by your extension do not require a corresponding onView activation event declaration for your extension to be activated.

For the built-in Timeline view, explicitly declare "activationEvents": ["onView:timeline"] in your extension manifest.

## onUri

This activation event is emitted and interested extensions will be activated whenever a system-wide Uri for that extension is opened. The Uri scheme is fixed to either vscode or vscode-insiders. The Uri authority must be the extension's identifier. The rest of the Uri is arbitrary.

```json
"activationEvents": [
    "onUri"
]
```

If the vscode.git extension defines onUri as an activation event, it will be activated in any of the following Uris are open:

- vscode://vscode.git/init
- vscode://vscode.git/clone?url=https%3A%2F%2Fgithub.com%2FMicrosoft%2Fvscode-vsce.git
- vscode-insiders://vscode.git/init (for VS Code Insiders)
