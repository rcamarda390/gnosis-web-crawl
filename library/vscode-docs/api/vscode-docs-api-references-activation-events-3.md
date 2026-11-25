---
title: "Activation Events: onWebviewPanel"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/activation-events.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Activation Events: onWebviewPanel."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events-4.md
---

# Activation Events

> Source: https://code.visualstudio.com/api/references/activation-events.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Activation Events: onWebviewPanel.

## onWebviewPanel

This activation event is emitted and interested extensions will be activated whenever VS Code needs to restore a [webview](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) with the matching viewType.

For example, the declaration of onWebviewPanel below:

```json
"activationEvents": [
    "onWebviewPanel:catCoding"
]
```

will cause the extension to be activated when VS Code needs to restore a webview with the viewType: catCoding. The viewType is set in the call to window.createWebviewPanel and you will need to have another activation event (for example, onCommand) to initially activate your extension and create the webview.

## onCustomEditor

This activation event is emitted and interested extensions will be activated whenever VS Code needs to create a [custom editor](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md) with the matching viewType.

For example, the declaration of onCustomEditor below:

```json
"activationEvents": [
    "onCustomEditor:catCustoms.pawDraw"
]
```

will cause the extension to be activated when VS Code needs to restore a custom editor with the viewType: catCustoms.pawDraw. The viewType is set in the [customEditors contribution point](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md) and bound to a provider with registerCustomEditorProvider.

> Note: Beginning with VS Code 1.74.0, custom editors contributed by your extension do not require a corresponding onCustomEditor activation event declaration for your extension to be activated.

## onAuthenticationRequest

This activation event is emitted and interested extensions will be activated whenever an extension requests an authentication session (via the authentication.getSession() API) with the matching providerId.

For example, the declaration of onAuthenticationRequest below:

```json
"activationEvents": [
    "onAuthenticationRequest:github"
]
```

will cause the extension to be activated when VS Code needs to retrieve an AuthenticationSession of type github.

> Note: Beginning with VS Code 1.74.0, authentication providers contributed by your extension do not require a corresponding onAuthenticationRequest activation event declaration for your extension to be activated.

## onStartupFinished

This activation event is emitted and interested extensions will be activated some time after VS Code starts up. This is similar to the * activation event, but it will not slow down VS Code startup. Currently, this event is emitted after all the * activated extensions have finished activating.

```json
"activationEvents": [
    "onStartupFinished"
]
```

## onTaskType

onTaskType:type is emitted whenever tasks of a certain type need to be listed or resolved.

```json
"activationEvents": [
    "onTaskType:npm"
]
```

> Note: Beginning with VS Code 1.76.0, tasks contributed by your extension do not require a corresponding onTaskType activation event declaration for your extension to be activated.

## onEditSession

onEditSession:scheme is emitted when an edit session is accessed with the given scheme.

```json
"activationEvents": [
    "onEditSession:file"
]
```

## onSearch

onSearch:scheme is emitted when a search is started in the folder with the given scheme.

```json
"activationEvents": [
    "onSearch:file"
]
```

## onOpenExternalUri

An activation event emitted whenever an external URI, such as an http or https link, is being opened.

```json
"activationEvents": [
    "onOpenExternalUri"
]
```

## onNotebook

onNotebook:type is emitted when the specified notebook document type is opened.

```json
"activationEvents": [
    "onNotebook:jupyter-notebook",
    "onNotebook:interactive"
]
```

## onRenderer

onRenderer:id is emitted when a notebook output renderer is used.

```json
"activationEvents": [
    "onRenderer:ms-toolsai.jupyter-renderers"
]
```

## onTerminal

onTerminal:shellType is emitted when a specific terminal with the given shell type is opened.

```json
"activationEvents": [
  "onTerminal:bash"
]
```

## onTerminalProfile

onTerminalProfile:id is emitted when a specific terminal profile is launched.

```json
"activationEvents": [
    "onTerminalProfile:terminalTest.terminal-profile"
]
```
