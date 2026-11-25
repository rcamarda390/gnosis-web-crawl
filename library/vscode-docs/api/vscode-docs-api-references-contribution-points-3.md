---
title: "Contribution Points: contributes.chatPromptFiles"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.chatPromptFiles."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-4.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.chatPromptFiles.

## contributes.chatPromptFiles

Contributes [prompt files](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) for Copilot Chat. Prompt files are reusable chat prompts that users can invoke as slash commands in chat. Use this contribution point to bundle ready-made prompts with your extension.

Each entry requires a path to a Markdown file relative to the extension root. You can optionally specify a when clause to conditionally enable the prompt. Specify the name and description metadata inside the Markdown file itself rather than in the contribution point.

```json
{
  "contributes": {
    "chatPromptFiles": [
      {
        "path": "./prompts/reviewAndCreateIssue.prompt.md"
      }
    ]
  }
}
```

### chatPromptFiles properties

| Property | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| path | string | Yes | Path to the Markdown file relative to the extension root. The path must resolve to a location inside the extension. |
| when | string | No | A [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) condition that must be true for this entry to be enabled. |

See the [chatInstructions](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) contribution point for contributing reusable instructions files.

## contributes.chatSkills

Contributes [Agent Skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) for Copilot Chat. Agent Skills are folders of instructions, scripts, and resources that Copilot can load when relevant to perform specialized tasks. Use this contribution point to bundle reusable skills with your extension.

Each entry requires a path to a SKILL.md file relative to the extension root. The SKILL.md file must follow the [Agent Skills specification](https://agentskills.io/specification), and its name field must match the parent directory name. You can optionally specify a when clause to conditionally enable the skill.

```json
{
  "contributes": {
    "chatSkills": [
      {
        "path": "./skills/my-skill/SKILL.md"
      }
    ]
  }
}
```

### chatSkills properties

| Property | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| path | string | Yes | Path to the SKILL.md file relative to the extension root. The path must resolve to a location inside the extension, and the parent directory name must match the name field in SKILL.md. |
| when | string | No | A [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) condition that must be true for this entry to be enabled. |

See [Contribute skills from extensions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) for the required skill structure and SKILL.md format.

## contributes.colors

Contributes new themable colors. These colors can be used by the extension in editor decorators and in the status bar. Once defined, users can customize the color in the workspace.colorCustomization setting and user themes can set the color value.

```json
{
  "contributes": {
    "colors": [
      {
        "id": "superstatus.error",
        "description": "Color for error message in the status bar.",
        "defaults": {
          "dark": "errorForeground",
          "light": "errorForeground",
          "highContrast": "#010203",
          "highContrastLight": "#feedc3",
        }
      }
    ]
  }
}
```

Color default values can be defined for light, dark and high contrast theme and can either be a reference to an existing color or a [Color Hex Value](by-subject/vscode-docs/api/vscode-docs-api-references-theme-color.md).

Extensions can consume new and existing theme colors with the ThemeColor API:

```ts
const errorColor = new vscode.ThemeColor("superstatus.error");
```
