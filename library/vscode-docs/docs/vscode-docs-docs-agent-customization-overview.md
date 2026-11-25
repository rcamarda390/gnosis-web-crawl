---
title: "Customize agents for your workflow"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-2.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow.

Agent customizations adapt agents to your coding standards, workflows, and development systems. Start by looking for an existing skill, plugin, or integration in a customization marketplace before creating your own. This guide helps you find, install, and verify customizations in Visual Studio Code, or create project-specific guidance.

To understand how customization types differ and work together, see [Agent customization concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Core concepts">
Learn about the different customization types and when to use each one.

* [Customization concepts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md)

</div>

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Tutorial">
Follow a hands-on walkthrough to customize AI for your project.

* [Customize AI for your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md)

</div>

## Choose how to customize

Start with a recurring task or an observed problem, such as the agent using the wrong test command. Choose a representative task and define the result you expect. If the agent already meets your needs, don't add a customization. Put one-time requirements in the current request instead.

| If you want to | Start with |
|----------------|------------|
| Adopt an existing workflow or packaged setup | Browse customization marketplaces for skills, plugins, and integrations |
| Stop repeating project commands and conventions | [Create or refine project instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) |
| Reuse a multi-step process specific to your team | [Create or adapt an agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) |
| Give a recurring role focused guidance and tools | [Create a custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) |
| Connect an external service | [Use a Copilot connector](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors) or [add an MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) |
| Run an action at specific events of the agent's workflow | [Configure a hook](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) |

To understand what each type contributes, see [customization building blocks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).
