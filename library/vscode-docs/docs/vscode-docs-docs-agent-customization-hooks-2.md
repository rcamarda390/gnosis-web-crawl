---
title: "Configure agent hooks in Visual Studio Code: Reuse hooks from a plugin"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure agent hooks in Visual Studio Code: Reuse hooks from a plugin."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks-3.md
---

# Configure agent hooks in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agent-customization/hooks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure agent hooks in Visual Studio Code: Reuse hooks from a plugin.

## Reuse hooks from a plugin

For an existing automation workflow, [browse customization marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for a plugin that includes hooks and their supporting scripts.

Before installing, review the scripts, required executables, and supported harness. Hooks can run when their configured events occur without the model requesting them. A marketplace listing doesn't establish that a hook's event format or commands are compatible with your session.

Follow the [plugin installation steps](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), complete the publisher's setup, and verify the hook's execution in the intended environment. Check for duplicate hook sources before also adding a standalone copy. If execution differs from your expectations, follow hook troubleshooting.

## Find and manage hooks

Select the harness before opening the hooks interface so the editor shows the relevant customization sources.

1. Open the Chat view or Agents window.
1. Select Copilot from the Session Target UI control.
1. Open the Agent Customizations editor:
   * In the Chat view, select Open Customizations in the title bar, and then Hooks.
   * In the Agents window, select Customizations in the sidebar, and then Hooks in the editor.
   * In the Chat view, enter /hooks in the chat input.
1. Select New Hook (plus icon) next to Workspace or User to create a hook, or select an existing hook to open its configuration.

To generate a hook with AI, describe the hook you want in chat. Review generated configuration and scripts against the destination reference before running them. Generation is not automatic migration or verification.

## Create your first Copilot hook

Start with a diagnostic that records only the tool name, not its arguments or result. This example creates a workspace hook and requires Node.js on the execution host. For a hook you can use across repositories, follow Set up a personal hook.

1. Open your project folder and select Copilot from the Session Target control.
1. Open the Agent Customizations editor and select the Hooks tab.
1. Select New Hook (plus icon) next to Workspace.
1. Select Pre-Tool Use. If existing hooks are listed, select Add new hook....
1. Select Create new hook config file..., choose the repository's .github/hooks folder if prompted, and enter audit as the file name.
1. In the generated configuration, use the JSON below. Complete the supporting script before testing the hook.

The editor creates and opens the configuration file. Use the preToolUse event name in this example because the script expects the corresponding camelCase payload:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "command": "node .github/hooks/log-tool-use.cjs",
        "timeoutSec": 10
      }
    ]
  }
}
```

Next, add the supporting script at .github/hooks/log-tool-use.cjs. The hook creation flow creates the configuration, not this script:

```javascript
const fs = require('node:fs');
const path = require('node:path');
const event = JSON.parse(fs.readFileSync(0, 'utf8'));
if (typeof event.toolName !== 'string') {
  throw new Error('Expected a Copilot preToolUse event with toolName.');
}
fs.appendFileSync(
  path.join(__dirname, 'tool-use.log'),
  `${JSON.stringify(event.toolName)}\n`
);
process.stdout.write('{}');
```
