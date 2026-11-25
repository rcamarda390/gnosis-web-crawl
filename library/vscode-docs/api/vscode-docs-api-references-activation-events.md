---
title: "Activation Events"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/activation-events.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Activation Events."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-activation-events-2.md
---

# Activation Events

> Source: https://code.visualstudio.com/api/references/activation-events.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Activation Events.

Activation Events is a set of JSON declarations that you make in the activationEvents field of package.json [Extension Manifest](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md). Your extension becomes activated when the Activation Event happens. Here is a list of all available Activation Events:

## Activation Events (continued 1)

- [onAuthenticationRequest](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onChatParticipant](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onCommand](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onCustomEditor](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onDebug](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
  - [onDebugAdapterProtocolTracker](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
  - [onDebugDynamicConfigurations](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
  - [onDebugInitialConfigurations](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
  - [onDebugResolve](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onEditSession](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onFileSystem](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onIssueReporterOpened](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onLanguage](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onLanguageModelTool](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onNotebook](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onOpenExternalUri](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onRenderer](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onSearch](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onStartupFinished](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onTaskType](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onTerminal](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
    - [onTerminalProfile](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
    - [onTerminalShellIntegration](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onUri](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onView](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onWalkthrough](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [onWebviewPanel](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)

## Activation Events (continued 2)

- [workspaceContains](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)
- [*](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md)

We also provide a reference of all fields in the [package.json extension manifest](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md).

## onLanguage

This activation event is emitted and interested extensions will be activated whenever a file that resolves to a certain language gets opened.

```json
"activationEvents": [
    "onLanguage:python"
]
```

The onLanguage event takes a [language identifier](https://code.visualstudio.com/docs/languages/identifiers) value.

Multiple languages can be declared with separate onLanguage entries in the activationEvents array.

```json
"activationEvents": [
    "onLanguage:json",
    "onLanguage:markdown",
    "onLanguage:typescript"
]
```

> Note: Beginning with VS Code 1.74.0, languages contributed by your extension do not require a corresponding onLanguage activation event declaration for your extension to be activated.

Additionally, if your extension needs to be activated before any language is used, you can use the generic onLanguage activation event to ensure this:

```json
"activationEvents": [
    "onLanguage"
]
```

> Note: It is best practice to activate only when a user needs your extension. If your extension works on a subset of languages, it is better for the user to list that subset than to activate on all languages.

## onCommand

This activation event is emitted and interested extensions will be activated whenever a command is being invoked:

```json
"activationEvents": [
    "onCommand:extension.sayHello"
]
```

> Note: Beginning with VS Code 1.74.0, commands contributed by your extension do not require a corresponding onCommand activation event declaration for your extension to be activated.
