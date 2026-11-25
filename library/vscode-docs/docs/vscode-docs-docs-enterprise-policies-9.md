---
title: "Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 7)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 7)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-10.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 7).

## VS Code enterprise policy reference (cont. 7)

| Policy<br>Setting ID | Description |
|:--|:--|
| ChatAllowedMcpServers | <span data-min-version="1.130">Allowlist of Model Context Protocol servers. When set, only servers matching an entry may be installed or run; omit entirely to allow all servers (subject to the deny list).</span> |
| ChatAllowManagedMcpServersOnly | <span data-min-version="1.132">Use only the enterprise-managed MCP allowlist when deciding which servers may run.</span> |
| ChatDeniedMcpServers | <span data-min-version="1.130">Denylist of Model Context Protocol servers. Servers matching any entry are blocked from being installed or run, even if they also match the allow list; deny rules always take precedence.</span> |
| McpGalleryServiceUrl | <span data-min-version="1.101">Configure the MCP Gallery service URL to connect to</span> |
| ChatPluginsEnabled<br>setting(chat.plugins.enabled) | <span data-min-version="1.116">Enable agent plugin integration in chat.</span> |
| ChatEnabledPlugins<br>setting(chat.plugins.enabledPlugins) | <span data-min-version="1.122">Plugin enablement. Keys are plugin IDs in {plugin}@{marketplace} form; values enable or disable the plugin.</span> |
| ChatExtraMarketplaces | <span data-min-version="1.122">Additional plugin marketplaces to query. Keys are marketplace names; values are GitHub shorthand (owner/repo[#ref]) or Git URIs ({url}[#ref]), optionally with an enterprise-managed auto-update override.</span> |
| CopilotSessionSync<br>setting(chat.sessionSync.enabled) | <span data-min-version="1.121">Enable session sync to GitHub.com for cross-device Copilot session history. When disabled by organization policy, session data is kept local only.</span> |
| ChatTemporaryDefaultToLocalHarness | <span data-min-version="1.142">Temporarily keeps Local available and prevents automatic selection of the Copilot harness, overriding rollout settings and managed sandbox and permission routing. Local does not enforce runtime-only sandbox and permission settings.</span> |

## VS Code enterprise policy reference (cont. 8)

| Policy<br>Setting ID | Description |
|:--|:--|
| ChatToolsEligibleForAutoApproval<br>setting(chat.tools.eligibleForAutoApproval) | <span data-min-version="1.107">Controls which tools are eligible for automatic approval. Tools set to 'false' will always present a confirmation and will never offer the option to auto-approve. The default behavior (or setting a tool to 'true') may result in the tool offering auto-approval options.</span> |
| ChatToolsAutoApprove<br>setting(chat.tools.global.autoApprove) | <span data-min-version="1.99">Global auto approve also known as "YOLO mode" disables manual approval completely for all tools in all workspaces, allowing the agent to act fully autonomously. This is extremely dangerous and is *never* recommended, even containerized environments like Codespaces and Dev Containers have user keys forwarded into the container that could be compromised. This feature disables critical security protections and makes it much easier for an attacker to compromise the machine. Note: This setting only controls tool approval and does not prevent the agent from asking questions. To automatically answer agent questions, use the #chat.autoReply# setting.</span> |
| ChatToolsTerminalEnableAutoApprove<br>setting(chat.tools.terminal.enableAutoApprove) | <span data-min-version="1.104">Controls whether to allow auto approval in the run in terminal tool.</span> |
| ChatHooks<br>setting(chat.useHooks) | <span data-min-version="1.109">Controls whether chat hooks are executed at strategic points during an agent's workflow. The Local agent harness loads hooks from the files configured in #chat.hookFilesLocations#. In Copilot sessions, turning this off stops repository hooks and hooks in custom agents from the next message, while hooks in ~/.copilot and in plugins still run. Copilot sessions use this setting from user settings or policy, not from workspace settings.</span> |
