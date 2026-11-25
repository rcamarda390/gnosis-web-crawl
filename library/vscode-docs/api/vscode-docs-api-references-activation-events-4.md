---
title: "Activation Events: onTerminalShellIntegration"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/activation-events.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Activation Events: onTerminalShellIntegration."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events-3.md
---

# Activation Events

> Source: https://code.visualstudio.com/api/references/activation-events.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Activation Events: onTerminalShellIntegration.

## onTerminalShellIntegration

onTerminalShellIntegration:shellType is emitted when a terminal with the given shell type has shell integration activated.

```json
"activationEvents": [
    "onTerminalShellIntegration:bash"
]
```

## onWalkthrough

onWalkthrough:id is emitted when a specified walkthrough is opened.

```json
"activationEvents": [
    "onWalkthrough:nodejsWelcome"
]
```

## onIssueReporterOpened

This activation event is emitted when the issue reporter is opened (for example, by using Help: Report Issue).

```json
"activationEvents": [
    "onIssueReporterOpened"
]
```

## onChatParticipant

An activation event emitted when the specified chat participant is invoked.

Chat participants are deprecated and are not supported in the Copilot harness. This event remains relevant for Local harness compatibility. See [Replace chat participants](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

```json
"activationEvents": [
    "onChatParticipant:my-chat-participant"
]
```

## onLanguageModelTool

An activation event emitted when the specified language model tool is invoked.

```json
"activationEvents": [
    "onLanguageModelTool:my-language-model-tool"
]
```

## Start up

The * activation event is emitted and interested extensions will be activated whenever VS Code starts up.

> Note: To ensure a great user experience, please use this activation event in your extension only when no other activation events combination works in your use-case.

```json
"activationEvents": [
    "*"
]
```

> Note: An extension can listen to multiple activation events, and that is preferable to listening to "*".

> Note: An extension must export an activate() function from its main module and it will be invoked only once by VS Code when any of the specified activation events is emitted. Also, an extension should export a deactivate() function from its main module to perform cleanup tasks on VS Code shutdown. Extension must return a Promise from deactivate() if the cleanup process is asynchronous. An extension may return undefined from deactivate() if the cleanup runs synchronously.
