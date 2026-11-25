---
title: "MCP configuration reference: Input variables for sensitive data"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Input variables for sensitive data."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-9.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Input variables for sensitive data.

## Input variables for sensitive data

Input variables in the VS Code format let you define placeholders for values such as API keys or passwords. They aren't supported in portable configuration files, and servers that require them aren't forwarded to Copilot harness sessions.

Forwarding rejects input and command variables before resolving them. Entering or caching the secret in a Local session feature(local-harness) first does not make the server available to Copilot. Keep the original configuration until a supported authentication method works in the destination harness.

When you reference an input variable using ${input:variable-id}, VS Code prompts you for the value when the server starts for the first time. The value is then securely stored for subsequent use. Learn more about [input variables](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) in VS Code.

Each input variable has a type that determines how VS Code prompts for the value. The following input types are supported:

* promptString: opens an input box to ask the user for a free-text value.
* pickString: shows a list of options for the user to choose from.
* command: runs a command and uses its result as the input value.

Common properties:

| Field | Required | Description | Example |
|-------|----------|-------------|---------|
| type | Yes | Type of input prompt: promptString, pickString, or command | "promptString" |
| id | Yes | Unique identifier to reference in server config | "api-key", "database-url" |

promptString properties:

| Field | Required | Description | Example |
|-------|----------|-------------|---------|
| description | Yes | User-friendly prompt text | "GitHub Personal Access Token" |
| default | No | Default value for the input | "https://localhost" |
| password | No | Hide typed input (default: false) | true for API keys and passwords |

pickString properties:

## Input variables for sensitive data (cont. 1)

| Field | Required | Description | Example |
|-------|----------|-------------|---------|
| description | Yes | User-friendly prompt text | "Select an environment" |
| options | Yes | Array of options to choose from. Each option is a string, or an object with label and value properties. | ["dev", "prod"] |
| default | No | Default value for the input | "dev" |

command properties:

| Field | Required | Description | Example |
|-------|----------|-------------|---------|
| command | Yes | Command ID to run to obtain the input value | "myExtension.getApiKey" |
| args | No | Arguments passed to the command. Can be a string, array, or object. | { "scope": "global" } |

<details>
<summary>Example server configuration with input variables</summary>

This example configures a local server that requires an API key:

```json
{
    "inputs": [
        {
            "type": "promptString",
            "id": "perplexity-key",
            "description": "Perplexity API Key",
            "password": true
        }
    ],
    "servers": {
        "perplexity": {
            "type": "stdio",
            "command": "npx",
            "args": [
                "-y",
                "server-perplexity-ask"
            ],
            "env": {
                "PERPLEXITY_API_KEY": "${input:perplexity-key}"
            }
        }
    }
}
```

</details>

## Development mode

For editor-managed servers, add a dev key to the server configuration to use _development mode_. This does not configure a server started independently by the Copilot runtime. The object has two properties:

* watch: A glob pattern, or an array of glob patterns, to watch for file changes that restart the MCP server. Available for all server types.
* debug: Enables you to set up a debugger with the MCP server. Currently, VS Code supports debugging Node.js and Python MCP servers. Available for stdio servers only.

Learn more about [MCP development mode](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md) in the MCP integration reference.
