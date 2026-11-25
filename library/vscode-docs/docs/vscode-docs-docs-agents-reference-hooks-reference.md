---
title: "Legacy Local hooks reference"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Legacy Local hooks reference."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference-2.md
---

# Legacy Local hooks reference

> Source: https://code.visualstudio.com/docs/agents/reference/hooks-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Legacy Local hooks reference.

Use this reference to interpret an existing Local hook feature(local-harness) while [migrating to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). For new hooks, start with [Configure agent hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md), which uses the shared Copilot runtime. The Local harness feature(local-harness) runs in the extension host and sends the payloads documented here even when it accepts a compatible configuration format.

For hooks executed by a provider harness, use the corresponding provider documentation:

* For Copilot sessions, use the [GitHub Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference).
* For Claude sessions, use the [Claude hooks reference](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md).
* For Codex sessions, use the [Codex hooks documentation](https://developers.openai.com/codex/hooks/).

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access.

If you select Local feature(local-harness) from the Session Target UI control, use this reference even when the hook file uses a Copilot or Claude-compatible format. The Local harness feature(local-harness) maps the configuration and then sends the payloads documented here.

For help choosing a harness, creating a hook, or migrating an existing hook, see [Configure agent hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md).

## Configuration format

A hook file contains a hooks object. Each property is a supported event name and its value is an array of command entries:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "type": "command",
        "command": "./scripts/validate-tool.sh",
        "windows": "powershell -File scripts\\validate-tool.ps1",
        "timeout": 15
      }
    ]
  }
}
```

### Command properties

Use an explicit type: "command" and at least one command property in this format. The Local parser also accepts entries without type as command hooks:

| Property | Type | Description |
|----------|------|-------------|
| type | string | Must be "command". |
| command | string | Default cross-platform command. |
| windows | string | Windows-specific command override. |
| linux | string | Linux-specific command override. |
| osx | string | macOS-specific command override. |
| cwd | string | Working directory, relative to the workspace root or absolute. Local expands ~ to the user home directory. |
| env | object | Additional environment variables. |
| timeout | number | Timeout in seconds. The default is 30 seconds. |

The harness selects an operating system override from the extension host platform. If an override is not defined for that platform, it uses command. Local accepts bash as a fallback for linux and osx, and powershell as a fallback for windows. It accepts timeoutSec when timeout is absent. Do not specify both timeout aliases when migrating; the Copilot runtime gives them the opposite precedence.

Local accepts PascalCase and Copilot event aliases in hook files; a numeric version does not select a different Local payload schema. It also accepts nested Claude command groups but ignores matcher values. See the [migration compatibility matrix](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) before reusing a file.
