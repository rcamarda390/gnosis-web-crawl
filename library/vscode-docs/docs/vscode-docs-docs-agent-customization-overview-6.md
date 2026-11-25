---
title: "Customize agents for your workflow: Repair marketplace installations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow: Repair marketplace installations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-7.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow: Repair marketplace installations.

## Repair marketplace installations

If a Marketplace-installed skill shows Missing files, select Repair to restore only the missing files. Repair preserves files that you edited or added. Installed indicates that the recorded target is available.

A Marketplace-installed customization and a local customization with the same name remain separate. Deleting the Marketplace installation doesn't remove the unrelated local customization.

## Manage customizations for remote sessions

Select the remote session before opening the editor. Its harness and remote workspace determine the relevant customizations, rather than the project open on your local machine.

The inventory can include customizations from these sources:

| Source | What it provides |
|--------|------------------|
| Remote workspace | Supported project customizations in the remote session's workspace or worktree. |
| Remote host | User-level configuration and installed customizations on the machine or in the Dev Container that runs the agent. |
| Connected client | Eligible user instructions, skills, custom agents, and contributions from plugins, extensions, and the Agents window. The client can also supply tools and supported MCP configurations. |

Client contributions depend on harness compatibility, discovery, and your enablement and sync choices. Connecting from another machine preserves the existing session's host-owned customizations, but can change the client contributions. [Client tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) require the client to remain connected.

For Dev Container sessions, configure host-owned customizations in the container's user home or workspace. The outer machine's user configuration isn't automatically inherited.

Not every client customization is forwarded:

* Standalone hook files aren't forwarded. Configure them in a supported location on the execution host, or use a [compatible plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md).
* Native Copilot user MCP configuration isn't forwarded to another host. See [MCP configuration sources](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).

Where Local and Remote groups appear, they distinguish client-supplied customizations from host-owned customizations. These labels identify the source, not whether the customization applies to the remote session.

## Manage customizations for remote sessions (cont. 1)

Some client-supplied entries are read-only reflections of their source configuration. Manage them at the source rather than trying to edit a remote copy. For host-owned customizations, use the actions and writable locations offered by the remote harness. A global change on the remote host can affect other sessions on that host, not just the selected session.

To connect to a host or resume its work, see [Run and manage remote agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md).
