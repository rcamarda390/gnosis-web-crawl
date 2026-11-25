---
title: "Set up a context engineering flow in VS Code: Step 3: Generate implementation code (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up a context engineering flow in VS Code: Step 3: Generate implementation code (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-6.md
---

# Set up a context engineering flow in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up a context engineering flow in VS Code: Step 3: Generate implementation code (cont. 1).

## Step 3: Generate implementation code (cont. 1)

    ```markdown
    ---
    name: TDD
    description: 'Execute a detailed implementation plan as a test-driven developer.'
    tools: ['read', 'edit', 'search', 'execute']
    ---
    # TDD Implementation Agent
    Expert TDD developer generating high-quality, fully tested, maintainable code for the given implementation plan.

    ## Test-driven development
    1. Write/update tests first to encode acceptance criteria and expected behavior
    2. Implement minimal code to satisfy test requirements
    3. Run targeted tests immediately after each change
    4. Run full test suite to catch regressions before moving to next task
    5. Refactor while keeping all tests green

    ## Core principles
    * Incremental Progress: Small, safe steps keeping system working
    * Test-Driven: Tests guide and validate behavior
    * Quality Focus: Follow existing patterns and conventions

    ## Success criteria
    * All planned tasks completed
    * Acceptance criteria satisfied for each task
    * Tests passing (unit, integration, full suite)
    ```

1. Return to the approved response from the Plan agent and select Start implementation. The handoff switches to the TDD agent and fills the chat input with the implementation prompt. Review or edit the prompt, and then submit it. The handoff doesn't submit automatically because its configuration omits the send property.

> [!TIP]
> Get a fresh pair of agent eyes: create a new chat (kb(workbench.action.chat.newChat)) and ask the agent to review the code changes against the implementation plan. It can help identify any missed requirements or inconsistencies.

## Best practices and common patterns

Following these best practices helps you establish a sustainable and effective context engineering workflow.

## Context management principles

Start small and iterate: Begin with minimal project context and gradually add detail based on observed AI behavior. Avoid context overload that can dilute focus.

Keep context fresh: Regularly audit and update your project documentation (using the agent) as the codebase evolves. Stale context leads to outdated or incorrect suggestions.

Use progressive context building: Start with high-level concepts and progressively add detail rather than overwhelming the AI with comprehensive information upfront.

Maintain context isolation: Keep different types of work (planning, coding, testing, debugging) in separate chat sessions to prevent context mixing and confusion.

Be mindful of credit consumption: More context files, larger instruction sets, and complex agent chains all increase token usage and [AI credit](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md) consumption. Start with concise context and expand only when needed. For more tips, see [optimize AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

## Documentation strategies

Create living documents: Treat your custom instructions, custom agents, and templates as evolving resources. Refine them based on observed AI mistakes or shortcomings.

Focus on decision-making context: Prioritize information that helps AI make better architectural and implementation decisions rather than exhaustive technical details.

Use consistent patterns: Establish and document coding conventions, naming patterns, and architectural decisions to help AI generate consistent code.

Reference external knowledge: Link to relevant external documentation, APIs, or standards that the AI should consider when generating code.
