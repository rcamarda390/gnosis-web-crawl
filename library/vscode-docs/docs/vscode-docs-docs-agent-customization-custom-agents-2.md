---
title: "Custom agents in VS Code: Create a custom agent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agents in VS Code: Create a custom agent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-3.md
---

# Custom agents in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agents in VS Code: Create a custom agent.

## Create a custom agent

> [!TIP]
> Before creating an agent, check whether a plugin already provides one for your task. [Browse and install plugins from a marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Review the plugin's included agents and harness compatibility before installing it.

The following steps use the Copilot harness and create a workspace agent that you can share through source control. Other harnesses have different file formats and tool rules. See [harness compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) before reusing the file with another harness.

1. Open your project folder and select the Copilot harness in chat.

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)) to open the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) and then select the Agents tab.

1. Select New Agent (plus icon) next to Workspace.

Screenshot showing the Agent Customizations editor and the dropdown to create a new custom agent.

1. Choose the workspace location and enter reviewer as the file name.

1. Replace the generated file contents with the following example. Adapt the review criteria to problems your team repeatedly encounters.

    ```markdown
    ---
    name: Reviewer
    description: Review code for incorrect behavior and missing tests without editing files
    tools: ['read', 'search']
    ---
    Review the code supplied in the request. Read related code and tests
    when needed to check the behavior.

    Focus on:
    * Incorrect behavior and unhandled errors.
    * Missing tests for important behavior and error cases.

    Report only actionable findings. For each finding, include the file
    and line, the problem, its impact, and a suggested fix or test.
    If you find no issues, say so and note anything you couldn't verify.

    Do not edit files or run terminal commands.
    ```

## Create a custom agent (cont. 1)

1. Save the file, then verify the agent before adding more configuration.

The YAML header names the agent and selects reading and search tools. The Markdown body defines the review criteria and expected output. No model preference, handoff, or subagent configuration is needed for this example.

If you prefer to create the file directly, save it as .github/agents/reviewer.agent.md, creating the folders if needed. You can also run Chat: New Custom Agent or ask an agent to generate a starter file. Review generated instructions and tool choices before using them.

## Verify your custom agent

Check both whether the agent is available and whether it produces the result you need:

1. Open Agents in the Agent Customizations editor and confirm that Reviewer is listed without file errors.
1. Start a new chat with the same harness and repository folder. Select Reviewer from the Agent dropdown.
1. Use Add Context to attach a small source file and its tests. Choose code you understand so you can check the findings. Send a request without repeating the agent's instructions:

    ```prompt-reviewer
    Review these files.
    ```

1. Check that the response focuses on behavior and missing tests, cites relevant file locations, and explains each finding's impact. Verify the findings against the code, not just the requested output format.
1. Review the tool activity and workspace changes. For this reviewer, expect reading and search activity, not file edits or terminal commands. It should not claim to have run tests.

If the result isn't useful, clarify one instruction and repeat the same task in a new chat. Keep the harness, model, input files, and available tools consistent when comparing results. See Troubleshoot custom agents if the agent is missing or uses unexpected capabilities.
