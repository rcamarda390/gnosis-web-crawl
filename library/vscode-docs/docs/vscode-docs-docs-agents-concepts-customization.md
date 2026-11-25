---
title: "Understand agent customization"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/customization.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand agent customization."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization-2.md
---

# Understand agent customization

> Source: https://code.visualstudio.com/docs/agents/concepts/customization.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand agent customization.

AI models have broad knowledge, but that knowledge isn't a substitute for your project's current requirements or your organization's internal practices. Agent customization adapts an agent to your environment by adding persistent context, repeatable workflows, specialized roles, external tools, and deterministic controls.

Focused customizations reduce repeated prompting and corrective work, which can help reduce [AI credit usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md). Keep guidance relevant because loaded content also consumes space in the model's context window.

This article explains how customization types differ, when they apply, and what they can and can't control. Use it to choose the right building blocks for your workflow. To install, create, and verify a customization, see [Customize agents for your workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Get started with customizations">
Follow a hands-on tutorial to discover the customization options and configure them for your project.

* [Customize AI for your project](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md)

</div>

## Customization building blocks

Each customization type contributes something different to the agent's work:

| Type | What it contributes |
|------|---------------------|
| [Instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md) | Standing guidance, such as coding conventions, supplied in files like AGENTS.md. Instructions can apply broadly or to particular files or tasks. |
| [Skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) | Task-specific workflows with instructions, scripts, and supporting resources. |
| [Custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) | Specialized roles with their own instructions and tool configuration. An agent can use skills as part of its work. |
| [Tools and integrations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) | Capabilities to query systems or take actions. Connect external services through [MCP servers](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) or managed [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors). |
| [Hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md) | Code that the harness runs at configured events, without relying on the model to request it. |
| [Plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) | Bundles of related customizations for installation and sharing. Marketplaces help you discover them. |

Skills can come from project or personal files, marketplaces and plugins, extensions, or MCP servers feature(mcp-skills). Their source doesn't change their role as task-specific guidance. See [Where skills come from](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) for source and harness requirements.

For saved prompts that you invoke explicitly, [prompt files](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-prompt-files.md) are available in Local harness sessions feature(local-harness) only.

## Customization building blocks (cont. 1)

You don't need a customization for a one-time requirement. Add it to the current request instead. When a problem repeats, [choose the smallest useful customization](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## How customizations combine

Multiple customizations can contribute to the same task. For example, when you ask the agent to add a checkout button:

* Project instructions specify which design-system components and TypeScript conventions to use.
* A component-building skill provides the workflow and templates for creating the component and its tests.
* A configured post-edit hook runs the project's formatter after file edits.

The instructions guide the implementation within the skill's workflow. The hook handles formatting without relying on the agent to remember that step.

Instructions, skills, and custom agents can all contain guidance. Keep shared project conventions in instructions, task-specific steps in skills, and role-specific guidance in custom agents. Avoid repeating the same rules across them, which makes updates harder and can introduce contradictions.
