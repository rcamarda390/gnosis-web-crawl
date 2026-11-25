---
title: "Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 5)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/policies.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 5)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies-9.md
---

# Centrally manage VS Code settings with policies

> Source: https://code.visualstudio.com/docs/enterprise/policies.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Centrally manage VS Code settings with policies: VS Code enterprise policy reference (cont. 5).

## VS Code enterprise policy reference (cont. 5)

| Policy<br>Setting ID | Description |
|:--|:--|
| ChatApprovedAccountOrganizations | <span data-min-version="1.118">Setting this policy to a non-empty list activates the Approved Account gate: all AI features are disabled until the user signs into a GitHub account whose organizations intersect this list AND the account-side policy data has resolved. Comparison is case-insensitive. Use '*' as a wildcard to accept any signed-in GitHub or GHE account (use this for GHE deployments where the organization list is not surfaced).</span> |
| ChatCanvases<br>setting(chat.canvases.enabled) | <span data-min-version="1.144">Controls whether Copilot sessions can use Canvases to present interactive content.</span> |
| CopilotCliCommand<br>setting(chat.copilotCliCommand.enabled) | <span data-min-version="1.143">Controls whether VS Code provides the copilot command for GitHub Copilot CLI. When disabled, VS Code setup on Windows and the Linux DEB and RPM packages don't add the command to PATH and remove the entry they added, VS Code doesn't install GitHub Copilot CLI, and integrated terminals don't include the command. A GitHub Copilot CLI that was installed separately isn't affected.</span> |
| ChatCopilotConnectors<br>setting(chat.customizations.copilotConnectors.enabled) | <span data-min-version="1.144">Enables Copilot connectors in the unified marketplace and exposes connected connector MCP servers in Chat Customizations and Copilot agent sessions.</span> |
| ChatCustomizationMarketplace<br>setting(chat.customizations.marketplace.enabled) | <span data-min-version="1.144">Shows Browse instead of Overview when a customization marketplace source is enabled. When disabled, marketplace discovery remains in the existing customization management pages.</span> |

## VS Code enterprise policy reference (cont. 6)

| Policy<br>Setting ID | Description |
|:--|:--|
| ChatStrictPluginOnlyCustomization | <span data-min-version="1.132">Blocks standalone user and workspace skills, agents, hooks, instructions, and MCP servers while keeping eligible plugin customizations available. When delivered through Copilot managed settings, also blocks executable Copilot extensions from user, workspace, and session directories.</span> |
| ChatDefaultConfiguration<br>setting(chat.defaultConfiguration) | <span data-min-version="1.144">Sets the default configuration for new agent sessions, as a JSON object with an optional "mode" ("interactive", "plan", or "autopilot") and "approvals" ("manual", "assisted", or "allowAll"). Users can still change them for each session.</span> |
| ChatDefaultModel<br>setting(chat.defaultModel) | <span data-min-version="1.127">Sets the default chat model for new conversations. Accepts "auto", a model family name (such as "opus" or "gemini"), or a full model id. Users can still switch the model within a conversation.</span> |
| ChatEditorPreferCopilotHarness<br>setting(chat.editor.preferCopilotHarness) | <span data-min-version="1.134">Configure whether VS Code uses the Agent Host Copilot SDK instead of the local harness for new editor chat sessions.</span> |
| ChatAgentExtensionTools<br>setting(chat.extensionTools.enabled) | <span data-min-version="1.99">Enable using tools contributed by third-party extensions. These tools are also disabled when your organization disables MCP.</span> |
| ChatAllowManagedHooksOnly | <span data-min-version="1.132">Allows hooks only from enterprise-managed sources and plugins force-enabled by policy.</span> |
| ChatMCP<br>setting(chat.mcp.access) | <span data-min-version="1.99">Controls access to installed Model Context Protocol servers.</span> |
