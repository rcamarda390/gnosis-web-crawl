---
title: "Use Agent Skills in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-2.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code.

Agent Skills are folders of instructions, scripts, and resources that AI agents can load when relevant to perform specialized tasks. Agent Skills is an [open standard](https://agentskills.io) that works across multiple AI agents, including GitHub Copilot in VS Code, GitHub Copilot CLI, the GitHub Copilot app, and the [experimental OpenAI Codex integration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

Unlike [custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) that primarily define coding guidelines, skills enable specialized capabilities and workflows that can include scripts, examples, and other resources. Skills you create are portable across skills-compatible agents, but supported locations and optional features vary by agent. Unless otherwise noted, the configuration options and controls on this page apply to Copilot.

For how skills compare with the other customization options, see [Customization concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).

Key benefits of Agent Skills:

* Specialize Copilot: Tailor capabilities for domain-specific tasks without repeating context
* Reduce repetition: Create once, use automatically across all conversations
* Compose capabilities: Combine multiple skills to build complex workflows
* Efficient loading: Only relevant content loads into context when needed

> [!TIP]
> Use the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) to discover, create, and manage all your agent customizations in one place. Run Chat: Open Customizations from the Command Palette.

## Agent Skills vs custom instructions

While both Agent Skills and custom instructions help customize Copilot's behavior, they serve different purposes:

| Feature | Agent Skills | Custom Instructions |
| ------- | ------------ | ------------------- |
| Purpose | Teach specialized capabilities and workflows | Define coding standards and guidelines |
| Portability | Reusable across skills-compatible coding agents, subject to each agent's supported locations and features | Reusable across experiences that support the selected [instruction format](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md) |
| Content | Instructions, scripts, examples, and resources | Instructions only |
| Scope | Task-specific, loaded on-demand | Always applied (or via glob patterns) |
| Standard | Open standard ([agentskills.io](https://agentskills.io)) | Multiple formats, such as AGENTS.md and .github/copilot-instructions.md |

For example, you can share a repository's .github/copilot-instructions.md between VS Code and [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions). Check the supported file locations and activation rules for each experience.

Use Agent Skills when you want to:

* Create reusable capabilities that work across different AI tools
* Include scripts, examples, or other resources alongside instructions
* Share capabilities with the wider AI community
* Define specialized workflows like testing, debugging, or deployment processes

Use custom instructions when you want to:

* Define project-specific coding standards
* Set language or framework conventions
* Specify code review or commit message guidelines
* Apply rules based on file types using glob patterns
