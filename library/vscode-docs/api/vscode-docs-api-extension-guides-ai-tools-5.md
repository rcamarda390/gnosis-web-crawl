---
title: "Language Model Tool API: Guidelines and conventions"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/tools.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Language Model Tool API: Guidelines and conventions."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools-4.md
---

# Language Model Tool API

> Source: https://code.visualstudio.com/api/extension-guides/ai/tools.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Language Model Tool API: Guidelines and conventions.

## Guidelines and conventions

- Naming: write clear and descriptive names for tools and parameters.

    - Tool name: should be unique, and clearly describe their intent. Structure the tool name in the format {verb}_{noun}. For example, get_weather, get_azure_deployment, or get_terminal_output.

    - Parameter name: should describe the parameter's purpose. Structure the parameter name in the format {noun}. For example, destination_location, ticker, or file_name.

- Descriptions: write detailed descriptions for tools and parameters.

    - Describe what the tool does and when it should and shouldn't be used. For example, "This tool retrieves the weather for a given location."
    - Describe what each parameter does and how it relates to the tool's functionality. For example, "The destination_location parameter specifies the location for which to retrieve the weather. It should be a valid location name or coordinates."
    - Describe important limitations or constraints of the tool. For example, "This tool only retrieves weather data for locations in the United States. It might not work for other regions."

- User confirmation: provide a confirmation message for the tool invocation. A generic confirmation dialog will always be shown for tools from extensions, but the tool can customize the confirmation message. Give enough context to the user to understand what the tool is doing.

- Error handling: when an error occurs, throw an error with a message that makes sense to the LLM. Optionally, provide instructions on what the LLM should do next, such as retrying with different parameters, or performing a different action.

Get more best practices for creating tools in the [OpenAI documentation](https://platform.openai.com/docs/guides/function-calling?api-mode=chat#best-practices-for-defining-functions) and [Anthropic documentation](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview).

## Related content

- [Language Model API reference](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md)
- [Register an MCP server in a VS Code extension](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md)
- [Use MCP tools in agent mode](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md)
