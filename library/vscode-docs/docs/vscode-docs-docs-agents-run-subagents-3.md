---
title: "Use subagents in Visual Studio Code: Run a custom agent as a subagent"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/subagents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use subagents in Visual Studio Code: Run a custom agent as a subagent."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents-4.md
---

# Use subagents in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/run/subagents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use subagents in Visual Studio Code: Run a custom agent as a subagent.

## Run a custom agent as a subagent

A custom agent defines reusable instructions, tools, and optional model preferences. Running it as a subagent delegates its role without switching the agent in your main conversation. Create one when you repeatedly need the same kind of investigation or review.

The following example creates a Codebase Researcher for Copilot sessions. For general creation, locations, and sharing, see [Create a custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md).

1. Select the Copilot harness and the workspace where you want to use the helper.
1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)), then select Agents.
1. Select New Agent (plus icon) next to Workspace, choose the workspace location, and enter codebase-researcher as the file name.
1. Replace the generated contents with this definition:

    ```markdown
    ---
    name: Codebase Researcher
    description: Find relevant code and explain existing patterns without modifying files
    user-invocable: false
    tools: ['read', 'search']
    ---
    Investigate the delegated question in the workspace.
    Return relevant file paths, an explanation of the existing behavior,
    and any unanswered questions.
    Do not edit files or run terminal commands.
    Stop after returning the findings. Leave implementation to the main agent.
    ```

1. Save the file and confirm that Codebase Researcher appears in the customization editor without file errors.

The description helps the main agent choose the helper. The tools list selects reading and search capabilities. user-invocable: false hides the helper from the main agent picker, not from delegation. Leave disable-model-invocation unset or false so other agents can invoke it.

## Run a custom agent as a subagent (cont. 1)

If you prefer to create the file directly, save it as .github/agents/codebase-researcher.agent.md. Don't copy a Local coordinator's agents allowlist into a Copilot agent: that field is Local-only. See [harness compatibility](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md) for supported fields and tool names.

## Invoke and verify the helper

Start a new chat in the same workspace with the Copilot harness. Keep a general-purpose agent selected and request the helper by name:

```prompt
Use the Codebase Researcher subagent to explain how authentication works
in this project. Report its findings in the main chat without implementing
any changes.
```

Check the delegated call and result:

* The main agent used the intended helper.
* Its tool activity is limited to reading and searching, without edits or terminal commands.
* Its response identifies relevant files, explains behavior, and states what it couldn't verify.

If the result isn't useful, refine the helper's instructions and repeat the task. Instructions alone don't enforce a read-only boundary. Keep the tool selection appropriate to the role and check the actual activity.

For a model preference, use completions in the agent file's model field to select a supported model. See [model configuration and harness differences](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md), rather than applying the Local model-selection rules to every harness.
