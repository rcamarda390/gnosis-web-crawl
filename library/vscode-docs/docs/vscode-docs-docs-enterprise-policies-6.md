---
title: "Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-7.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 1).

## VS Code enterprise policy reference (cont. 1)

| Policy<br>Setting ID | Description |
|:--|:--|
| AgentsVoice<br>setting(agents.voice.enabled) | <span data-min-version="1.137">Enable the Voice Mode panel in the chat view for voice-driven coding conversations.</span> |
| ChatAgentMode<br>setting(chat.agent.enabled) | <span data-min-version="1.99">When enabled, agent mode can be activated from chat and tools in agentic contexts with side effects can be used.</span> |
| ChatAgentNetworkFilter<br>setting(chat.agent.networkFilter) | <span data-min-version="1.116">When enabled, network access by agent tools (fetch tool, integrated browser) is restricted according to #chat.agent.sandbox.network.allowedDomains# and #chat.agent.sandbox.network.deniedDomains#. Domain filtering is also applied to those tools when #chat.agent.sandbox.enabled# is enabled. Changes may not take full effect until VS Code is restarted.</span> |
| ChatAgentSandboxAllowUnsandboxedCommands<br>setting(chat.agent.sandbox.allowUnsandboxedCommands) | <span data-min-version="1.116">Deprecated. Controls whether Local agent terminal commands can run outside the sandbox after user confirmation when sandbox restrictions would block the command. Use the sandbox.allowBypass managed setting to control sandbox bypass in Copilot Agent Host.</span> |
| ChatAgentSandboxEnabled<br>setting(chat.agent.sandbox.enabled) | <span data-min-version="1.116">Deprecated. Controls whether the Local agent uses sandboxing to restrict what tools can do. In Copilot Agent Host, this legacy policy supplies an overridable sandbox default, not a mandatory requirement. Use the runtime-native sandbox.enabled managed setting to require sandboxing in Copilot Agent Host.</span> |

## VS Code enterprise policy reference (cont. 2)

| Policy<br>Setting ID | Description |
|:--|:--|
| ChatAgentAllowedNetworkDomains<br>setting(chat.agent.sandbox.network.allowedDomains) | <span data-min-version="1.116">Allowed domains for network access by agent tools (fetch tool, integrated browser) when #chat.agent.networkFilter# is enabled. In Copilot Agent Host sessions with sandboxing (#chat.agent.sandbox.enabled#) enabled, also restricts the integrated browser when outbound network access (#chat.agent.sandbox.network.allowNetwork#) is allowed; an empty allow list adds no sandbox restriction. This list does not enable outbound access. Supports wildcards like *.example.com. Outside sandboxing, when both allowed and denied lists are empty, all domains are blocked. Denied domains (see #chat.agent.sandbox.network.deniedDomains#) take precedence. Changes may not take full effect until VS Code is restarted.</span> |
| ChatAgentSandboxAllowNetwork<br>setting(chat.agent.sandbox.network.allowNetwork) | <span data-min-version="1.127">Deprecated. Controls whether the Local agent sandbox allows outbound connections to all network domains while preserving file system restrictions. Use the sandbox.userPolicy.network.allowOutbound managed setting to enforce outbound network restrictions in Copilot Agent Host.</span> |
| ChatAgentDeniedNetworkDomains<br>setting(chat.agent.sandbox.network.deniedDomains) | <span data-min-version="1.116">Denied domains for network access by agent tools (fetch tool, integrated browser) when #chat.agent.networkFilter# is enabled. Also applies to the integrated browser in sandboxed Copilot Agent Host sessions (#chat.agent.sandbox.enabled#); allowing outbound network access (#chat.agent.sandbox.network.allowNetwork#) does not bypass this list. Takes precedence over #chat.agent.sandbox.network.allowedDomains#. Supports wildcards like *.example.com. Changes may not take full effect until VS Code is restarted.</span> |
