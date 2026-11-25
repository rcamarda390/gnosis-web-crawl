---
title: "Language Model Tool API: 1. Static configuration in package.json"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Tool API: 1. Static configuration in package.json."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-3.md
---

# Language Model Tool API

> Source: https://code.visualstudio.com/api/extension-guides/ai/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Tool API: 1. Static configuration in package.json.

## 1. Static configuration in package.json

The first step to define a language model tool in your extension is to define it in the package.json file of your extension. This configuration includes the tool name, description, input schema, and other metadata:

1. Add an entry for your tool in the contributes.languageModelTools section of your extension's package.json file.

1. Give the tool a unique name:

    | Property | Description |
    | -------- | ----------- |
    | name | The unique name of the tool, used to reference the tool in the extension implementation code. Format the name in the format {verb}_{noun}. See naming guidelines. |
    | displayName | The user-friendly name of the tool, used for displaying in the UI. |

1. If the tool can be used with [agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md) or referenced in a chat prompt with #, add the following properties:

    Users can enable or disable the tool in the Chat view, similar to how this is done for [Model Context Protocol (MCP) tools](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md).

    | Property | Description |
    | -------- | ----------- |
    | canBeReferencedInPrompt | Set to true if the tool can be used with [agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md) or referenced in chat. |
    | toolReferenceName | The name for users to reference the tool in a chat prompt via #. |
    | icon | The icon to display for the tool in the UI. |
    | userDescription | User-friendly description of the tool, used for displaying in the UI. |

1. Add a detailed description in modelDescription. This information is used by the LLM to determine in which context your tool should be used.

    - What exactly does the tool do?
    - What kind of information does it return?
    - When should and shouldn't it be used?
    - Describe important limitations or constraints of the tool.

1. If the tool takes input parameters, add an inputSchema property that describes the tool's input parameters.

## 1. Static configuration in package.json (cont. 1)

    This JSON schema describes an object with the properties that the tool takes as input, and whether they are required. File paths should be absolute paths.

    Describe what each parameter does and how it relates to the tool's functionality.

1. Add a when clause to control when the tool is available.

    The languageModelTools contribution point lets you restrict when a tool is available for agent mode or can be referenced in a prompt by using a [when clause](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md). For example, a tool that gets the debug call stack information, should only be available when the user is debugging.

    ```json
    "contributes": {
        "languageModelTools": [
            {
                "name": "chat-tools-sample_tabCount",
                ...
                "when": "debugState == 'running'"
            }
        ]
    }
    ```

<details>
<summary>Example tool definition</summary>

The following example shows how to define a tool that counts the number of active tabs in a tab group.

## 1. Static configuration in package.json (cont. 2)

```json
"contributes": {
    "languageModelTools": [
        {
            "name": "chat-tools-sample_tabCount",
            "tags": [
                "editors",
                "chat-tools-sample"
            ],
            "toolReferenceName": "tabCount",
            "displayName": "Tab Count",
            "modelDescription": "The number of active tabs in a tab group in VS Code.",
            "userDescription": "Count the number of active tabs in a tab group.",
            "canBeReferencedInPrompt": true,
            "icon": "$(files)",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "tabGroup": {
                        "type": "number",
                        "description": "The index of the tab group to check. This is optional- if not specified, the active tab group will be checked.",
                        "default": 0
                    }
                }
            }
        }
    ]
}
```

</details>
