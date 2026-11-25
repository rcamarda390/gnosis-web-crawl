---
title: "Use Agent Skills in VS Code: Where skills come from"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code: Where skills come from."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-3.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code: Where skills come from.

## Where skills come from

Skills can come from the following sources:

* Built-in skills: The Agents window includes skills such as /automate to [turn a task into a recurring automation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md). No installation is needed.
* Project or personal files: Create a skill, copy and adapt one, or use skills included in a repository.
* Marketplaces and plugins: Install individual skills or use skills bundled in an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).
* Extensions: Installed VS Code extensions can contribute skills.
* MCP servers: Connected servers can supply skills feature(mcp-skills) for Copilot harness sessions.

Supported sources depend on your [agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md). For project and personal skill directories, see Skill locations.

## Use an existing skill

Start with an existing skill when it provides the workflow you need. [Browse customization marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) to install an individual skill or find one bundled in an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). You can also copy and adapt a skill for your project. Review the requirements for [reusing customizations across harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) before choosing a source and location.

A skill includes its full directory, not only the SKILL.md file: scripts, templates, examples, and other resources can be part of the workflow.

## Install a skill from the Customization Marketplace (Preview)

Use the Customization Marketplace to find and install skills from configured sources. Marketplace discovery is enabled by default. The experimental GitHub Feed requires a harness that provides marketplace search. Local sessions don't provide this source, and organization policy can restrict access.

1. Open the Agent Customizations editor and select Browse.
1. From the source menu, select GitHub Feed, and then search for a skill by name or add @type:skill to your search.
1. Select a skill and review its publisher, source, and included files.
1. Select Install, and choose a supported user or workspace destination when prompted.
1. Verify the installed skill in a session with the intended harness.

To reuse skills bundled in a plugin, select a plugin marketplace from the source menu and [install the plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). If your team's marketplace isn't listed, [add it through Configure Marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).

VS Code doesn't overwrite an existing skill at the selected destination. If another supported location contains a skill with the same name, both skills appear on the Skills page. The source or publisher image identifies the Marketplace installation, and Copy Relative Path shows its exact location.

VS Code tracks the directory of each skill installed from the Marketplace. Deleting that skill from the Skills page doesn't remove a local skill with the same name in another location.

If files from a Marketplace-installed skill are missing, Browse shows Missing files. Select Repair to restore only the missing packaged files. Files that you changed or added remain unchanged.

For source availability and setup, see [Discover and install existing customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).
