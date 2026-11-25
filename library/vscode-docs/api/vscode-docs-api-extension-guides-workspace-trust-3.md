---
title: "Workspace Trust Extension Guide: Configurations (settings)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/workspace-trust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Workspace Trust Extension Guide: Configurations (settings)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-workspace-trust-2.md
---

# Workspace Trust Extension Guide

> Source: https://code.visualstudio.com/api/extension-guides/workspace-trust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workspace Trust Extension Guide: Configurations (settings).

## Configurations (settings)

First, you should review your settings to determine if they need to take trust into account. As described above, a workspace may define a value for a setting that your extension consumes that is malicious to the use. If you identify settings that are vulnerable, you should use 'limited' for the supported property and list the setting ID in the restrictedConfigurations array.

When you add a setting ID to the restrictedConfigurations array, VS Code will only return the user-defined value of the setting in Restricted Mode. Your extension then doesn't need to make any additional code changes to handle the setting. When trust is granted, a configuration change event will fire in addition to the Workspace Trust event.

## Debug extensions

VS Code will prevent debugging in Restricted Mode. For this reason, debugging extensions generally do not need to require trust and should select true for the supported property. However, if your extension provides additional functionality, commands, or settings that are not part of the built-in debugging flow, you should use 'limited' and follow the above guidance.

## Task providers

Similar to debugging, VS Code prevents running tasks in Restricted Mode. If your extension provides additional functionality, commands, or settings that are not part of the built-in tasks flow, you should use 'limited' and follow the above guidance. Otherwise, you can specify supported: true.

## Testing Workspace Trust

See the [Workspace Trust user guide](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) for details on enabling and configuring Workspace Trust.
