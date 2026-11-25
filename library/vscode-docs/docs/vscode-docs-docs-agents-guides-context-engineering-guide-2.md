---
title: "Set up a context engineering flow in VS Code: Step 1: Curate project-wide context"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Set up a context engineering flow in VS Code: Step 1: Curate project-wide context."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-context-engineering-guide-3.md
---

# Set up a context engineering flow in VS Code

> Source: https://code.visualstudio.com/docs/agents/guides/context-engineering-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up a context engineering flow in VS Code: Step 1: Curate project-wide context.

## Step 1: Curate project-wide context

Start with concise project instructions that address a repeated problem, such as using the wrong test command or missing an architectural constraint. Reuse existing project documentation for supporting detail instead of copying it all into the instructions file.

Why this helps: The agent could find this information in the codebase, but it might be buried in comments or scattered across multiple files. By providing a concise summary of the most important information, you help the agent to always have critical context available for decision-making.

1. Identify existing documentation relevant to the problem, such as ARCHITECTURE.md or CONTRIBUTING.md. Create a supporting document only when the necessary information is missing.

    > [!TIP]
    > If relevant documentation is missing, use AI to draft it, then review the result for accuracy. Choose only the document your task needs:
    > * Generate an ARCHITECTURE.md (max 2 page) file that describes the overall architecture of the project.
    > * Generate a PRODUCT.md (max 2 page) file that describes the product functionality of the project.
    > * Generate a CONTRIBUTING.md (max 1 page) file that describes developer guidelines and best practices for contributing to the project.

1. Create a .github/copilot-instructions.md [instructions file](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) at the root of your repository.

    For the Local workflow in this guide, this file is included when setting(github.copilot.chat.codeGeneration.useInstructionFiles) is on, which is the default.

1. Put essential rules directly in the instructions file and link to supporting documentation for detail. Adapt the following example to documents that exist in your repository.

    The following example .github/copilot-instructions.md file provides a starting point:

## Step 1: Curate project-wide context (cont. 1)

    ```markdown
    # [Project Name] Guidelines

    * [Product Vision and Goals](../PRODUCT.md): Understand the high-level vision and objectives of the product to ensure alignment with business goals.
    * [System Architecture and Design Principles](../ARCHITECTURE.md): Overall system architecture, design patterns, and design principles that guide the development process.
    * [Contributing Guidelines](../CONTRIBUTING.md): Overview of the project's contributing guidelines and collaboration practices.

    Suggest to update these documents if you find any incomplete or conflicting information during your work.
    ```

> [!TIP]
> Start small, keeping the initial project-wide context concise and focused on the most critical information. If uncertain, focus on high-level architecture and only add new rules to address errors or incorrect behavior the agent makes repeatedly (for example, using the wrong shell command, ignoring certain files).

Markdown links don't guarantee that linked content reaches the model. Local's setting(chat.includeReferencedInstructions) setting is off by default. For a task that needs a supporting document, attach it or ask the agent to read it, then [verify inclusion and behavior](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md).
