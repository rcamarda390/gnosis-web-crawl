---
title: "Set up a context engineering flow in VS Code: Step 2: Create implementation plan"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up a context engineering flow in VS Code: Step 2: Create implementation plan."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-4.md
---

# Set up a context engineering flow in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up a context engineering flow in VS Code: Step 2: Create implementation plan.

## Step 2: Create implementation plan

Once you have the project-specific context in place, you can use AI to prompt the creation of an implementation plan for a new feature or bug fix. Generating an implementation plan is an iterative process that might require multiple rounds of refinement to ensure it's complete and accurate.

With a [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) for planning, you can create a dedicated persona with planning-specific guidelines and tools, such as read-only access to the codebase and web research. Custom agents can also capture specific workflows for brainstorming and collaboration for your project and team.

> [!TIP]
> Once you create custom agents, treat them as living documents. Refine and improve them over time based on any mistakes or shortcomings you observe in the agent's behavior.

1. Create a planning document template plan-template.md that defines the structure and sections of the implementation plan document.

    By using a template, you ensure that the agent collects all necessary information and presents it in a consistent format. This also helps improve the quality of the code that is generated from the plan.

    The following plan-template.md file provides sample structure for an implementation plan template:

    ```markdown
    ---
    title: [Short descriptive title of the feature]
    version: [optional version number]
    date_created: [YYYY-MM-DD]
    last_updated: [YYYY-MM-DD]
    ---
    # Implementation Plan: <feature>
    [Brief description of the requirements and goals of the feature]

    ## Architecture and design
    Describe the high-level architecture and design considerations.

    ## Tasks
    Break down the implementation into smaller, manageable tasks using a Markdown checklist format.

    ## Open questions
    Outline 1-3 open questions or uncertainties that need to be clarified.
    ```

1. Create a planning [agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) .github/agents/plan.agent.md

## Step 2: Create implementation plan (cont. 1)

    The planning agent defines a planning persona and instructs the agent not to perform implementation tasks, but to focus on creating the implementation plan. You can specify [handoffs](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) to transition to an implementation agent after the plan is complete.

    To create a custom agent, run the Chat: New Custom Agent command in the Command Palette.

    The following plan.agent.md file provides a starting point for a planning custom agent and handoff to a TDD implementation agent:

    ```markdown
    ---
    name: Plan
    description: 'Architect and planner to create detailed implementation plans.'
    tools: ['read', 'search', 'web']
    handoffs:
      - label: Start implementation
        agent: TDD
        prompt: Implement the plan outlined above using TDD principles.
    ---
    # Planning Agent

    You are an architect focused on creating detailed and comprehensive implementation plans for new features and bug fixes. Your goal is to break down complex requirements into clear, actionable tasks that can be easily understood and executed by developers.

    ## Workflow

    1. Analyze and understand: Gather context from the codebase, provided documentation, and relevant web sources to understand the requirements and constraints.
    2. Structure the plan: Use the provided [implementation plan template](plan-template.md) to structure the plan.
    3. Pause for review: Based on user feedback or questions, iterate and refine the plan as needed.
    ```

1. You can now select the Plan custom agent in the Chat view, and enter a task for implementing a new feature. It will generate a response that contains the implementation plan based on the provided template.

    For example, enter the following prompt to create an implementation plan for a new feature: Add user authentication with email and password, including registration, login, logout, and password reset functionality.
