---
title: "Integrate MCP servers with Copilot: Local harness sampling controls"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/mcp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate MCP servers with Copilot: Local harness sampling controls."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp-7.md
---

# Integrate MCP servers with Copilot

> Source: https://code.visualstudio.com/api/extension-guides/ai/mcp.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate MCP servers with Copilot: Local harness sampling controls.

## Local harness sampling controls

For editor-managed sampling in the Local harness feature(local-harness), the user authorizes access to models. MCP: List Servers > Configure Model Access restricts the models available to that server. The editor selects from the allowed models when applying modelPreferences.

Screenshot showing the Local harness authorization prompt for an MCP server to access models.

Screenshot showing the Local harness Configure Model Access dialog for an MCP server.

MCP: List Servers > Show Sampling Requests opens the editor-managed sampling log. These controls don't configure Copilot runtime sampling in other harnesses.

## MCP development mode in VS Code

For editor-managed server development, add a dev key to the VS Code configuration format. These restart and debugger controls apply to the editor-managed process used by Local, not to the native Copilot runtime. Forwarding a definition doesn't transfer this development mode.

The dev object has two properties:

* watch: A glob pattern, or an array of glob patterns, to watch for file changes that restart the MCP server.
* debug: Enables you to set up a debugger with the MCP server. Currently, VS Code supports debugging Node.js and Python MCP servers.

    <details>
    <summary>Node.js MCP server</summary>

    To debug a Node.js MCP server, set the debug.type property to node.

    ```json
    {
        "servers": {
            "my-mcp-server": {
                "type": "stdio",
                "command": "node",
                "cwd": "${workspaceFolder}",
                "args": [ "./build/index.js" ],
                "dev": {
                    "watch": "src/**/*.ts",
                    "debug": { "type": "node" }
                }
            }
        }
    }
    ```

    </details>

    <details>
    <summary>Python MCP server</summary>

    To debug a Python MCP server, set the debug.type property to debugpy, and optionally set the debug.debugpyPath property to the path of the debugpy module if it is not installed in the default Python environment.

    ```json
    {
        "servers": {
            "my-python-mcp-server": {
                "type": "stdio",
                "command": "python",
                "cwd": "${workspaceFolder}",
                "args": [ "./server.py" ],
                "dev": {
                    "watch": "**/*.py",
                    "debug": {
                        "type": "debugpy",
                        "debugpyPath": "/path/to/debugpy"
                    }
                }
            }
        }
    }
    ```

    </details>

## Local server output

The following screenshots show errors and output for an editor-managed Local harness feature(local-harness) connection:

Screenshot showing an MCP server error in a Local chat session.

Select the error notification and Show Output, or run MCP: List Servers, select the editor-managed server, and choose Show Output. Its log doesn't describe a separate native connection to the same server.

Screenshot showing output from an editor-managed MCP server.

</details>

## Related content

* [Author an agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).
* [MCP configuration reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).
* [Model Context Protocol documentation](https://modelcontextprotocol.io/).
