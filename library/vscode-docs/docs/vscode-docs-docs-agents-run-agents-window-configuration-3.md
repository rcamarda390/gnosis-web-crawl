---
title: "Configure the Agents window: Use VS Code extensions in the Agents window"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure the Agents window: Use VS Code extensions in the Agents window."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-configuration-4.md
---

# Configure the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure the Agents window: Use VS Code extensions in the Agents window.

## Use VS Code extensions in the Agents window

Choose which installed VS Code extensions run in the Agents window without changing their enablement in the editor window. Extensions must be installed in your default VS Code profile.

To give an agent new tools, follow [Add extension tools for the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md). That workflow covers installation, extension enablement, and tool selection in both the editor and the Agents window. The options below apply to extensions generally, including those that don't contribute tools.

Extensions that contribute only static content, such as themes, grammars, languages, and keybindings, activate automatically.

## Manage extensions (Experimental)

Use the Extensions section of the Agent Customizations editor to find, install, and manage extensions for the Agents window. This experimental section requires setting(extensions.experimental.agentsWindowManagement). If the section isn't visible, turn on this setting.

1. In the Agents window, select Customizations in the sidebar, or run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)).

1. Select Extensions.

1. Search for an extension. For a Marketplace result, select Install to add it and enable it in the Agents window.

1. To manage an installed extension, turn it on or off, or open its context menu and select Uninstall.

1. If Restart Required or Reload Required appears, select Restart Extensions or Reload Window to apply the change.

Enabling or disabling an extension affects only the Agents window. Installing or uninstalling also changes your VS Code installation.

The list groups extensions by their support for the Agents window:

* AI Features: extensions that contribute AI features, such as tools, MCP servers, or skills, but haven't declared support for the Agents window.
* Supported: extensions that support the Agents window. These extensions are enabled by default.
* Other Extensions: other installed extensions that haven't declared support for the Agents window.

The setting(extensions.experimental.agentsWindowSuggestions) setting controls whether extension suggestions appear for the Agents window.

For extensions that haven't declared support, warnings identify unsupported features such as views or debuggers.

## Override extension support by ID

As an alternative to the Extensions section, use setting(extensions.supportAgentsWindow) to override support for individual extension IDs:

```json
"extensions.supportAgentsWindow": {
    "myextension.id": true
}
```

Set an extension ID to true to enable it even when it would otherwise be disabled, or to false to disable it even when it is supported by default. Reload the Agents window after changing this setting. These overrides don't affect editor windows.

Extension support is still evolving. If an extension doesn't behave as expected, [file an issue](https://github.com/microsoft/vscode/issues).

## Personalize chat

Add a decorative chat background, use the interactive VS Code pet, or adjust how chat content appears. Learn how to [personalize chat](by-subject/vscode-docs/docs/vscode-docs-docs-chat-chat-overview.md).

### Set a group icon and color

Give [custom session groups](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md) distinct icons and colors to recognize related work in a busy list.

Right-click a group header and select Change Icon... to search for an icon, or Change Color... to choose a color from the theme-aware palette.

To restore either default, open its picker and select Reset to default. Resetting one doesn't change the other. Both choices persist after reload.
