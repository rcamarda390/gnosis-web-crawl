---
title: "Language Model Tool API: 2. Tool implementation (cont. 2)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Tool API: 2. Tool implementation (cont. 2)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-3.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-5.md
---

# Language Model Tool API

> Source: https://code.visualstudio.com/api/extension-guides/ai/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Tool API: 2. Tool implementation (cont. 2).

## 2. Tool implementation (cont. 2)

    ```ts
    async invoke(
        options: vscode.LanguageModelToolInvocationOptions<ITabCountParameters>,
        _token: vscode.CancellationToken
    ) {
        const params = options.input;
        if (typeof params.tabGroup === 'number') {
            const group = vscode.window.tabGroups.all[Math.max(params.tabGroup - 1, 0)];
            const nth =
                params.tabGroup === 1
                    ? '1st'
                    : params.tabGroup === 2
                        ? '2nd'
                        : params.tabGroup === 3
                            ? '3rd'
                            : `${params.tabGroup}th`;
            return new vscode.LanguageModelToolResult([new vscode.LanguageModelTextPart(`There are ${group.tabs.length} tabs open in the ${nth} tab group.`)]);
        } else {
            const group = vscode.window.tabGroups.activeTabGroup;
            return new vscode.LanguageModelToolResult([new vscode.LanguageModelTextPart(`There are ${group.tabs.length} tabs open.`)]);
        }
    }
    ```

View the full source code for implementing a [language model tool](https://github.com/microsoft/vscode-extension-samples/blob/main/chat-sample/src/tools.ts) in the VS Code Extension Samples repository.

## Tool-calling flow

When a user sends a chat prompt, the following steps occur:

1. Copilot determines the list of available tools based on the user's configuration.

    The list of tools consists of built-in tools, tools registered by extensions, and tools from [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md). You can contribute to agent mode via extensions or MCP servers (shown in green in the diagram).

1. Copilot sends the request to the LLM and provides it with the prompt, chat context, and the list of tool definitions to consider.

    The LLM generates a response, which might include one or more requests to invoke a tool.

1. If needed, Copilot invokes the suggested tool(s) with the parameter values provided by the LLM.

    A tool response might result in more requests for tool invocations.

1. If there are errors or follow-up tool requests, Copilot iterates over the tool-calling flow until all tool requests are resolved.

1. Copilot returns the final response to the user, which might include responses from multiple tools.
