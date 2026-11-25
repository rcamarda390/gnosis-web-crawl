---
title: "Use prompt files in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/prompt-files.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use prompt files in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files-2.md
---

# Use prompt files in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/prompt-files.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use prompt files in VS Code.

Prompt files simplify prompting for common tasks by encoding them as standalone Markdown files that you invoke as slash commands in chat. Each prompt file includes task-specific context and guidelines about how the task should be performed.

Unlike [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) that are applied automatically, you invoke prompt files manually in chat. See [customization building blocks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md) to understand how instructions, skills, custom agents, and other customizations differ.

Use prompt files to:

* Simplify prompting for common tasks, such as scaffolding a new component, running and fixing tests, or preparing a pull request
* Override default behavior of a custom agent, such as creating a minimal implementation plan or generating mockups for API calls

With Local feature(local-harness) selected, use the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) to discover, create, and manage prompt files. Run Chat: Open Customizations from the Command Palette.

> [!IMPORTANT]
> Prompt files run only in Local harness sessions feature(local-harness) in the Chat view. The Local harness is deprecated and will be removed by February 2027. Before then, [convert existing prompt files to skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) for use with the Copilot harness. For new reusable workflows, create an [agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md).

Before writing a prompt file, consider [reusing a skill from the Customization Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) for the same task. This installs a skill, not a Local prompt file. Follow the skill's harness requirements and invocation instructions.

## Create a prompt file

Before creating a prompt file, select the Local harness feature(local-harness) in the Chat view. Choose whether to store the file in your workspace or user profile. Workspace prompt files are available to Local sessions in that workspace. User prompt files are available to Local sessions across workspaces in the same profile.

Use the Agent Customizations editor to create the file in the selected scope:

1. In the Chat view, select Open Customizations in the title bar to open the Agent Customizations editor, and then select Prompts.

1. Select New Prompt (plus icon) next to the Workspace or User group, depending on where you want to store the prompt file.

Screenshot of the Agent Customizations editor, showing the Prompts tab and the options to create a new prompt file.

1. Select the location and enter a file name for your prompt file. This is the default name that appears when you type / in chat.

1. Replace the generated content with this self-contained prompt:

    ```markdown
    ---
    name: review-api-security
    agent: agent
    description: Review a REST API implementation for common security risks
    argument-hint: [API folder or file]
    ---
    Review the REST API implementation identified by the user. If no path is provided, ask which folder or file to review.

    Check authentication, authorization, input validation, sensitive-data handling, and rate limiting. Do not claim that a control exists unless the available code demonstrates it.

    Return a Markdown TODO list grouped by high, medium, and low priority. For each item, cite the relevant file and explain the risk. If you find no issue in a category, say what you checked.
    ```

1. Save the file. You can modify it later by opening it in the Agent Customizations editor.

As alternatives, run Chat: New Prompt File or Chat: New Untitled Prompt File from the Command Palette (kb(workbench.action.showCommands)), or enter /prompts in a Local chat to open Configure Prompt Files.
