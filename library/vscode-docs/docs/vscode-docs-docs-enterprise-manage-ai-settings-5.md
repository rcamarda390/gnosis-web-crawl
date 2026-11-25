---
title: "Manage AI settings in enterprise environments: Claude and Codex availability (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Claude and Codex availability (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-6.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Claude and Codex availability (cont. 1).

## Claude and Codex availability (cont. 1)

vscode.allowedHarnesses only lifts the default managed-settings restriction. Other controls still apply, including vscode.temporaryAllowLocalHarness: false and device policies that disable a harness.

Setting setting(chat.agentHost.claudeAgent.enabled) or setting(chat.agentHost.codexAgent.enabled) to true does not grant an exception to the default restriction. Setting the Claude3PIntegration or Codex3PIntegration device policy to true does not grant one either. Using a Claude API key or a ChatGPT account does not bypass the default restriction.

This restriction applies to harness availability, not to Claude or OpenAI models selected in a Copilot harness session. Model availability is governed separately.

#### If Claude or Codex is missing

If you need access to one of these harnesses:

1. Run Developer: Policy Diagnostics from the Command Palette to inspect the effective Claude3PIntegration and Codex3PIntegration policies and their sources.
1. Contact the IT team that deployed the managed settings. Share which harness is unavailable and the relevant policy values and sources.
1. If you don't know who owns the settings, ask your IT help desk to route the request to the administrator responsible for Copilot enterprise-managed settings or device management.

Ask the administrator which harnesses are approved for your work and whether the deployed configuration needs review. You cannot restore access by changing your user or workspace settings.

## Runtime policies and harness selection

The default restriction on Claude and Codex is separate from automatic routing to the Copilot harness. Starting with VS Code 1.143, the following managed settings require the Copilot harness unless the administrator enables the temporary Local default:

* sandbox.enabled set to true.
* A nonempty permissions.deny rule list.

Other permissions.* settings and an empty deny list do not trigger that routing.

To prohibit Local, Claude, and Codex, set vscode.temporaryAllowLocalHarness to false in enterprise-managed settings. This control is available from version 1.143 and takes precedence over vscode.temporaryDefaultToLocalHarness: true. Setting it to true does not override other policies.

A default is not a harness requirement. The ChatEditorPreferCopilotHarness device policy prefers Copilot when a new editor chat would otherwise use Local, but does not prohibit other harnesses.

The temporary Local default does not grant an exception to the default Claude and Codex restriction. Use vscode.allowedHarnesses to permit those harnesses while enterprise-managed settings apply. For conversation and archive behavior when Copilot is required, see [continue an existing Local conversation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md).
