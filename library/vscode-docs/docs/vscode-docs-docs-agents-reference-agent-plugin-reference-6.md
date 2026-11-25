---
title: "Agent plugin authoring reference: Reference plugin paths in hook commands"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Reference plugin paths in hook commands."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-7.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Reference plugin paths in hook commands.

## Reference plugin paths in hook commands

Use a plugin-root reference rather than hardcoding its installation directory. These references identify the package root, not the current repository or the folder containing the hook configuration:

| Plugin format | Token | Environment variable |
|---------------|-------|----------------------|
| Agent Plugins 1.0 | ${PLUGIN_ROOT} | PLUGIN_ROOT |
| Copilot | ${PLUGIN_ROOT} | PLUGIN_ROOT |
| Claude | ${CLAUDE_PLUGIN_ROOT} | CLAUDE_PLUGIN_ROOT |
| Legacy OpenPlugin | ${PLUGIN_ROOT} | PLUGIN_ROOT |

For example, include the [converted review script](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) as scripts/review-tool-copilot.cjs in the package structure above. In an Agent Plugins 1.0 package, put this configuration in com.github.copilot/hooks/hooks.json:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      {
        "type": "command",
        "command": "node \"${PLUGIN_ROOT}/scripts/review-tool-copilot.cjs\"",
        "env": { "REVIEW_TOOL_NAME": "<copilot-tool-name>" },
        "timeoutSec": 10
      }
    ]
  }
}
```

Replace <copilot-tool-name> with the tool to review. The quoted script path keeps installations containing spaces as one command argument. This example requires Node.js on the execution host and does not write into the installed package.

The [plugin parser](https://github.com/microsoft/vscode/blob/1.142.0/src/vs/platform/agentPlugins/common/pluginParsers.ts) defines the format-specific hook-root references and their command-path expansion. Use the token and hook-file location for your package format; do not copy an installed cache path. Before testing the package in a disposable Copilot session, deactivate any standalone copy of the same hook.

## Supported hook events

Use the shared harness's [event reference](https://docs.github.com/en/copilot/reference/hooks-reference#hook-event-input-payloads) for plugin-wide hooks.

Hooks in a plugin-provided custom agent's frontmatter are [scoped to that agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md). VS Code forwards those hooks when passing the agent to Copilot. The agent appearing in the picker doesn't prove its hooks run, so verify the expected events and decisions in a trusted session. Keep agent-specific hooks in the agent's frontmatter rather than broadening them to plugin-wide execution.

## How plugin hooks interact with other hooks

Plugin-wide hooks run alongside other applicable hook sources. For Copilot preToolUse, a denial blocks the tool call. Return no decision when the hook should leave the normal permission flow unchanged. Review the runtime's timeout and failure rules before relying on a hook for validation.

Disabling a plugin also disables its hooks. Unless enterprise policy controls the plugin's enablement, you can [enable or disable plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) globally or for a specific workspace from the Agent Customizations editor, where supported by the harness. Global enablement isn't isolated to the active user profile.
