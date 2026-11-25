---
title: "Use Agent Skills in VS Code: Use skills from an MCP server"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-skills.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Agent Skills in VS Code: Use skills from an MCP server."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills-4.md
---

# Use Agent Skills in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-skills.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Agent Skills in VS Code: Use skills from an MCP server.

## Use skills from an MCP server

feature(mcp-skills)

An [MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) can provide Agent Skills alongside its tools. These skills supply reusable instructions for working with a service, without requiring you to copy a skill directory into your project. This feature requires the [Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md) and isn't available in Local harness sessions feature(local-harness).

1. Enable the setting(chat.agentHost.mcpSkills.enabled) setting. It is off by default.
1. [Add an MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md) that provides skills, following the publisher's setup instructions.
1. Start a new session with the Copilot harness. Changing the setting doesn't affect sessions that are already running.
1. Ask the agent to describe the skills available from that server.
1. With that session selected, run Chat: Open Customizations and select Skills. Server-provided skills appear under Skills from \<server\>. Open a skill to inspect its read-only instructions.
1. In chat, type / and select a skill, shown as /<server>:<skill>, or ask the agent to use it.

Before the agent loads instructions from a server, it asks Allow Skills from \<server\>?. Only allow instructions from servers you trust. Your choice applies to that server:

| Choice | Effect |
|--------|--------|
| Allow Once | Allow skills for the current session, including later turns. A new session asks again. |
| Always Allow | Allow skills in the current and future sessions, including after a reload. |
| Not Now | Decline for the current turn. A later turn can ask again. |
| Never | Decline in the current and future sessions, including after a reload. |

This approval is separate from [MCP server trust](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md).

## Use skills from an MCP server (cont. 1)

If skills don't appear, confirm that the server is fully running and authenticated, and that you started a new session after enabling the setting. If sign-in hasn't started, ask the agent to call a read-only tool from that server to trigger authentication.

## Copy and adapt an existing skill

1. Review the skill's instructions, scripts, and other resources before adding it to your workspace.
1. Copy the entire skill directory to a supported project or personal location for your harness.
1. Adapt the SKILL.md file to your needs. Check commands, file paths, dependencies, and assumptions about the project.
1. Update any supporting scripts, templates, or examples that the adapted instructions use.
1. Verify the adapted skill before sharing it.

> [!TIP]
> Only reuse skills you trust. Skills can include scripts that run tools or interact with external systems. Review [security considerations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md) before using them.
