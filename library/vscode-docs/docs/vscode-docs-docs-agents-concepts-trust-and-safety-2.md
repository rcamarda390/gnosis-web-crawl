---
title: "Understand trust and safety for AI agents: Trust boundaries"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand trust and safety for AI agents: Trust boundaries."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety-3.md
---

# Understand trust and safety for AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand trust and safety for AI agents: Trust boundaries.

## Trust boundaries

VS Code's security model uses trust boundaries to limit the potential impact of untrusted code. Trust must be granted before a boundary is considered trusted. A single trust decision can cover related boundaries, such as a workspace and its MCP server configuration.

* Workspace: controls whether VS Code enables features like tasks, debugging, and workspace settings that can execute code from the project. An untrusted workspace runs in [restricted mode](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md), which also disables agents.
* Extension publisher: controls whether extensions from a given publisher can be installed and run. VS Code prompts you to [trust the publisher](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-runtime-security.md) before activating their extensions.
* MCP server: controls whether an MCP server can start and provide tools. Servers configured in .vscode/mcp.json or workspace-root .mcp.json inherit Workspace Trust. Servers from other sources can require a [separate MCP server trust decision](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md) and prompt again after configuration changes.
* Network destination: [URL approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) controls requests to a site. Some editor-managed tools, including Local harness web fetch feature(local-harness), use the [Trusted Domains](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) list. Don't assume every harness uses that list or asks you to review the returned content. URL approval and [sandbox network restrictions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) are different controls.

Trust permits access or execution; it doesn't certify that every result or action is safe. For configuring and reviewing these decisions, see [AI security in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md).

## Trust boundaries (cont. 1)

Authorizing a [Copilot connector](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) feature(copilot-connectors) grants access to the connected service. This is separate from approval of individual tool calls. The session's permission and approval settings still determine whether a tool action requires confirmation.

## Where information goes

Working on local files doesn't necessarily mean AI processing stays on your machine. Consider three separate flows:

* Model requests include the context supplied to the selected model, such as messages, code snippets, instructions, and tool results. The model can be hosted by a provider even when the agent edits files locally.
* External tools communicate with the services they connect to. Tool inputs can send information to a service, and returned content can become context for a later model request.
* Stored history and memory can persist beyond the current request. Where they are stored and who can access them depend on the harness, service, and configuration. See [session history](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-session-history.md) and [agent memory](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-memory.md).

Local model execution doesn't by itself make a workflow offline. Connected tools, indexing, and other services can still use the network. A sandbox also isn't a guarantee that no data leaves your machine: permitted network access and tools outside the sandbox have separate controls.

Before sharing work code or sensitive information, review your organization's requirements and the applicable provider's data-handling policies. For GitHub Copilot, see the [GitHub Copilot Trust Center](https://resources.github.com/copilot-trust-center/). Models accessed through other credentials or your own API key follow the applicable provider's terms. VS Code telemetry settings are separate from AI-provider data handling.
