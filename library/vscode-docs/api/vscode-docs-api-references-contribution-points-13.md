---
title: "Contribution Points: contributes.languageModelTools"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: contributes.languageModelTools."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-12.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-14.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: contributes.languageModelTools.

## contributes.languageModelTools

Contributes [language model tools](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) that the language model can invoke automatically as part of an agentic coding workflow. Tools extend agent mode with domain-specific capabilities such as querying databases, calling external APIs, or interacting with the editor.

Define each tool in the contributes.languageModelTools section, then register the implementation with vscode.lm.registerTool in your extension activation.

```json
{
  "contributes": {
    "languageModelTools": [
      {
        "name": "my-extension_queryDatabase",
        "displayName": "Query Database",
        "modelDescription": "Executes a read-only SQL query against the project database and returns the results as JSON. Use this tool when the user asks about data stored in the database.",
        "canBeReferencedInPrompt": true,
        "toolReferenceName": "queryDatabase",
        "icon": "$(database)",
        "inputSchema": {
          "type": "object",
          "properties": {
            "query": {
              "type": "string",
              "description": "The SQL SELECT statement to execute."
            }
          },
          "required": ["query"]
        }
      }
    ]
  }
}
```

## languageModelTools properties

| Property | Type | Required | Description |
| -------- | ---- | -------- | ----------- |
| name | string | Yes | Unique name of the tool used in the extension implementation. Use the {verb}_{noun} format and prefix with your extension name to avoid collisions. |
| displayName | string | Yes | User-friendly name displayed in the UI. |
| modelDescription | string | Yes | Description used by the language model to decide when and how to invoke the tool. Be precise: explain what the tool does, what it returns, and when it should or should not be used. |
| userDescription | string | No | User-facing description displayed in the UI alongside the tool name. |
| canBeReferencedInPrompt | boolean | No | Set to true to allow the tool to be used by agents or referenced via # in a chat prompt. When true, users can enable or disable the tool in the Chat view. |
| toolReferenceName | string | No | The name users type after # to reference this tool in a chat prompt (for example, #queryDatabase). Required when canBeReferencedInPrompt is true. |
| icon | string | No | Icon shown in the UI, using the [icon ID](by-subject/vscode-docs/api/vscode-docs-api-references-icons-in-labels.md) format (for example, $(database)). |
| inputSchema | object | No | JSON Schema that describes the tool's input parameters. The schema must describe an object with typed properties. |
| when | string | No | A [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md) that controls when the tool is available. For example, restrict a debugging tool with "debugState == 'running'". |
| tags | string[] | No | Tags used to categorize or group the tool. |

See the [Language Model Tool API guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) for implementation details, including how to handle confirmations, stream results, and define typed input parameters.
