---
title: "Set up a context engineering flow in VS Code: Step 2: Create implementation plan (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up a context engineering flow in VS Code: Step 2: Create implementation plan (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-5.md
---

# Set up a context engineering flow in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up a context engineering flow in VS Code: Step 2: Create implementation plan (cont. 2).

## Step 2: Create implementation plan (cont. 2)

    You can also provide a full GitHub issue URL as context. Review the agent's interpretation of the issue and correct any missing requirements before you approve the plan.

1. Optionally, create a [prompt file](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md) .github/prompts/plan-qna.prompt.md that invokes the Plan agent and instructs the agent to create an implementation plan from a provided feature request.

    The following plan-qna.prompt.md file provides a varied starting point for the planning prompt, using the same workflow but adding a clarification step.

    ```markdown
    ---
    agent: Plan
    description: Create a detailed implementation plan.
    ---
    Briefly analyze my feature request, then ask me 3 questions to clarify the requirements. Only then start the planning workflow.
    ```

1. In the Chat view, enter the /plan-qna slash command to invoke the clarifying planning prompt and provide details about the feature you want to implement in your prompt.

    For example, enter the following prompt: /plan-qna add a customer details page for displaying and editing customer information

    The agent will ask clarifying questions to better understand the requirements before creating the implementation plan, reducing any misunderstandings.

> [!TIP]
> Use custom agents to define workflows that follow a multi-turn process with specific tools. Use them stand-alone or in combination with prompt files to add different variants and configurations of the same workflows.

## Step 3: Generate implementation code

After you have generated and refined the implementation plan, you can now use AI to implement the feature by generating code from the implementation plan.

1. For smaller tasks, you can directly implement the feature by prompting the agent to generate code based on the implementation plan.

    For larger or complex features, you can switch to Agent and prompt it to save the implementation plan to a file (for example, <my-feature>-plan.md). You can then open a new chat and reference the implementation plan file in your prompt to reset the chat context.

1. You can now instruct the agent to implement the feature based on the implementation plan you created in the previous step.

    For example, enter a chat prompt like implement #<my-plan>.md, which references the implementation plan file.

    > [!TIP]
    > Agent is optimized for executing multi-step tasks and figuring out how to best accomplish a goal based on the plan and your project context. You only need to provide the plan file or reference it in your prompt.

1. For a more customized workflow, create a [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) .github/agents/tdd.agent.md specialized in implementing code based on a plan.

    The following tdd.agent.md file provides a starting point for a test-driven implementation custom agent.
