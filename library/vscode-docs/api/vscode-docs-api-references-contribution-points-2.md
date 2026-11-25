---
title: "Contribution Points: contributes.breakpoints"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.breakpoints."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-3.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.breakpoints.

## contributes.breakpoints

Usually a debugger extension will also have a contributes.breakpoints entry where the extension lists the language file types for which setting breakpoints will be enabled.

```json
{
  "contributes": {
    "breakpoints": [
      {
        "language": "javascript"
      },
      {
        "language": "javascriptreact"
      }
    ]
  }
}
```

## contributes.chatAgents

Contributes [custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) for Copilot Chat. Custom agents are pre-configured AI personas with specific instructions and tool restrictions. Use this contribution point to bundle reusable custom agents with your extension so they appear alongside user-defined agents in the agents dropdown.

Each entry requires a path to a .agent.md file relative to the extension root. You can optionally specify a when clause to conditionally enable the agent. Specify the agent's name, description, and other metadata inside the .agent.md frontmatter rather than in the contribution point.

```json
{
  "contributes": {
    "chatAgents": [
      {
        "path": "./agents/planner.agent.md"
      }
    ]
  }
}
```

### chatAgents properties

| Property | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| path | string | Yes | Path to the .agent.md file relative to the extension root. The path must resolve to a location inside the extension. |
| when | string | No | A [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) condition that must be true for this entry to be enabled. |
| sessionTypes | string[] | No | The chat session types where this agent should be offered. |

See [Custom agents in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) for the required .agent.md file format, including the name, description, tools, and model frontmatter fields.

## contributes.chatInstructions

Contributes [instructions files](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) for Copilot Chat. Instructions files provide custom guidelines that are automatically included in chat requests to steer the behavior of Copilot. Use this contribution point to bundle reusable instructions with your extension, such as coding conventions, framework-specific guidelines, or domain-specific rules.

Copilot automatically applies contributed instructions when the user's chat request is relevant to the instructions' use case. You do not need to manually attach them.

Each entry requires a path to a Markdown file relative to the extension root. You can optionally specify a when clause to control when the instructions are enabled. Specify the name and description metadata inside the Markdown file itself rather than in the contribution point.

```json
{
  "contributes": {
    "chatInstructions": [
      {
        "path": "./prompts/textMateGuidelines.instructions.md"
      }
    ]
  }
}
```

You can use an optional when clause to conditionally enable the instructions based on context:

```json
{
  "contributes": {
    "chatInstructions": [
      {
        "path": "./prompts/textMateGuidelines.instructions.md",
        "when": "resourceExtname == .tmLanguage"
      }
    ]
  }
}
```

### chatInstructions properties

| Property | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| path | string | Yes | Path to the Markdown file relative to the extension root. The path must resolve to a location inside the extension. |
| when | string | No | A [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) condition that must be true for this entry to be enabled. |

See the [chatPromptFiles](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) contribution point for contributing reusable prompt files.
