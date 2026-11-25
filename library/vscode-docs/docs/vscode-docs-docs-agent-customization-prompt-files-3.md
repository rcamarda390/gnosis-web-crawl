---
title: "Use prompt files in VS Code: Locations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/prompt-files.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use prompt files in VS Code: Locations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files-4.md
---

# Use prompt files in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/prompt-files.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use prompt files in VS Code: Locations.

## Locations

You can define prompt files for a specific workspace or at the user level, where they are available across all your workspaces. The following table lists the default file locations that the Local harness feature(local-harness) uses for prompt files.

| Scope | Default file location |
|-------|-----------------------|
| Workspace | .github/prompts folder |
| User profile | Your user data (specific to your VS Code profile) |

To create a user-level prompt file, use the Agent Customizations editor or the Chat: New Prompt File command.

> [!TIP]
> In a monorepo, enable setting(chat.useCustomizationsInParentRepositories) to discover prompt files from the parent repository root. Learn more about [parent repository discovery](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## File format

Prompt files are Markdown files with the .prompt.md extension. The optional YAML frontmatter header configures the prompt's behavior:

| Field | Required | Description |
| --- | --- | --- |
| description | No | A short description of the prompt. |
| name | No | The name of the prompt, used after typing / in chat. If not specified, the file name is used. |
| argument-hint | No | Hint text shown in the chat input field to guide users on how to interact with the prompt. |
| agent | No | The agent used for running the prompt: ask, agent, plan, or the name of a [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md). By default, the current agent is used. If tools are specified, the default agent is agent. |
| model | No | The language model used when running the prompt. If not specified, the currently selected model in model picker is used. |
| tools | No | A list of tool names that are available for this Local harness feature(local-harness) prompt. Can include built-in tools, MCP tools, or tools contributed by extensions. To include all tools of an MCP server, use the <server name>/* format. Existing tool-set references are deprecated; see [Replace tool sets](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).<br/>Learn more about [tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md). |

> [!NOTE]
> If a given tool is not available when running the prompt, it is ignored.

The body contains the prompt text in Markdown format. Provide specific instructions, guidelines, or any other relevant information that you want the AI to follow.

#### Reference files

You can reference files in the prompt body by using Markdown links or the #file: syntax.

## File format (cont. 1)

* For files in your workspace, use paths relative to the prompt file. For example, [coding standards](https://code.visualstudio.com/docs/instructions/coding.instructions.md) references a file in a sibling instructions folder.
* For files in your environment user home folder, use ~ or start the path with ~/. A standalone ~ references the user home folder, and a path such as ~/prompts/style-guide.md resolves from that folder.

Use Unix-style / path separators to keep prompt files portable across operating systems.

The following example uses both reference formats to reference files in the user home folder:

```markdown
Review [my personal instructions](~/copilot/instructions.md).
Use #file:~/templates/component.md as the component template.
```

To reference agent tools in the body text, use the #tool:<tool-name> syntax. For example, to reference the browser tool, use #tool:browser.

> [!TIP]
> If you want the user to provide additional information, you can use the vscode/askQuestion tool. You can also use a syntax like ${input:variableName}, ${input:variableName:placeholder}. Most language models understand this syntax and will prompt for these inputs.

## Tool list priority

You can specify the list of available tools for both a custom agent and prompt file by using the tools metadata field. Prompt files can also reference a custom agent by using the agent metadata field.

The list of available tools in chat is determined by the following priority order:

1. Tools specified in the prompt file (if any)
2. Tools from the referenced custom agent in the prompt file (if any)
3. Default tools for the selected agent (if any)
