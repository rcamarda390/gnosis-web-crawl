---
title: "Common Capabilities: Display Notifications"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-capabilities/common-capabilities.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Common Capabilities: Display Notifications."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-common-capabilities.md
---

# Common Capabilities

> Source: https://code.visualstudio.com/api/extension-capabilities/common-capabilities.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Common Capabilities: Display Notifications.

## Display Notifications

Almost all extensions need to present information to the user at some point. VS Code offers three APIs for displaying notification messages of different severity:

- [window.showInformationMessage](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)
- [window.showWarningMessage](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)
- [window.showErrorMessage](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)

## Quick Pick

With the [vscode.QuickPick](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API, you can easily collect user input or let the user make a selection from multiple options. The [QuickInput sample](https://github.com/microsoft/vscode-extension-samples/tree/main/quickinput-sample) illustrates the API.

## File Picker

Extensions can use the [window.showOpenDialog](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API to open the system file picker and select files or folders.

## Output Channel

The Output Panel displays a collection of [OutputChannel](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md), which are great for logging purposes. You can easily take advantage of it with the [window.createOutputChannel](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API.

## Progress API

You can use the [vscode.Progress](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API for reporting progress updates to the user.

Progress can be shown in different locations using the [ProgressLocation](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) option:

- In the Notifications area
- In the Source Control view
- General progress in the VS Code window

The [Progress sample](https://github.com/microsoft/vscode-extension-samples/tree/main/progress-sample) illustrates this API.
