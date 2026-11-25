---
title: "Manage AI settings in enterprise environments: Configure agent tool approvals (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Configure agent tool approvals (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-11.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-13.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Configure agent tool approvals (cont. 2).

## Configure agent tool approvals (cont. 2)

Set ChatToolsTerminalEnableAutoApprove to false to turn off rule-based terminal auto-approval. For Local harness feature(local-harness) sessions, this policy does not prevent automatic approval of sandboxed commands or approval through session-level permissions.

For Copilot harness sessions, the policy requires approval for commands that run through the built-in shell tool. Set ChatAgentHostCustomTerminalTool to false to keep these sessions on that tool.

Learn more about [tool approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

## Control GitHub environments

feature(github-environments)

Registering a development machine as a [GitHub environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) lets developers access its agent sessions from supported Copilot clients. Administrators can control this registration and connection path to meet remote-access and data-handling requirements while allowing approved cross-device work.

Set the ChatAgentHostGitHubEnvironments device policy to false to prevent sharing a machine as a GitHub environment and discovering or connecting to other registered machines through this feature. The policy controls setting(chat.agentHost.githubEnvironments.enabled) and requires VS Code 1.144 or later. Turning off Copilot preview features through organization policy also forces this setting off.

This control doesn't govern all remote connectivity. It isn't a blanket restriction on SSH or dev tunnels, and it doesn't configure other clients' policies. Review those access paths separately before treating it as an organization-wide remote-access boundary.

## Configure agent sandboxing

For Copilot harness sessions, use the [session sandbox controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) and verify the [effective sandbox policy](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) on the machine where commands run.

<a id="deploy-copilot-managed-sandbox-settings"></a>

Use the shared sandbox key in enterprise-managed settings to enforce supported minimum sandbox restrictions. Follow the [sandbox schema and minimum client versions](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#sandbox). Verify policy delivery and the [effective sandbox policy](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) where the agent runs, including remote hosts and containers. Local harness feature(local-harness) sessions cannot enforce these runtime-only controls.

<details>
<summary>Sandbox device policies for Local harness sessions</summary>

The following VS Code device policies are deprecated and apply to Local harness feature(local-harness) sessions. They do not enforce sandboxing for Copilot harness sessions.

| Policy | Local-session behavior |
|--------|------------------------|
| ChatAgentSandboxEnabled | Requires or disables sandboxing for supported terminal commands. |
| ChatAgentSandboxAllowNetwork | Controls outbound network access for sandboxed terminal commands. |
| ChatAgentSandboxAllowUnsandboxedCommands | Controls whether a command can run outside the sandbox after user confirmation. |

Local harness feature(local-harness) sessions approve sandboxed terminal commands automatically. The terminal auto-approval policy controls rule-based approval, not sandbox auto-approval.

</details>
