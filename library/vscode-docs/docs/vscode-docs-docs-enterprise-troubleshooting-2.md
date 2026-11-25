---
title: "Troubleshoot managed installations: Check enforcement scope"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Troubleshoot managed installations: Check enforcement scope."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting-3.md
---

# Troubleshoot managed installations

> Source: https://code.visualstudio.com/docs/enterprise/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot managed installations: Check enforcement scope.

## Check enforcement scope

Use these checks when diagnostics show the expected value but the operation still behaves differently.

1. Check whether the control applies to the affected client, feature, and harness, rather than only whether its value was delivered. Review [device-policy coverage differences](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). For example, ChatAgentMode is not a universal restriction on agent sessions.

1. Distinguish a starting default from a restriction. A managed model default does not prevent a developer from selecting another available model in a conversation. See [managed model defaults](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

1. For runtime controls, identify the execution host. In a remote or container session, check the machine or container where commands run, not only the connecting device. Confirm that the harness supports the control and that the host meets its prerequisites.

1. For a Copilot harness sandbox issue, run /sandbox policy in the affected session and compare its host, paths, and network restrictions with the intended configuration. Follow [execution-environment verification](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md).

1. In an approved test environment, exercise one permitted operation and one harmless operation that should be blocked. Check the actual result, not only whether an approval prompt appears. Follow [workflow and control verification](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md).

Keep organizational controls in place while investigating. Don't use a less-restricted harness or grant a broad exception as a generic troubleshooting step.

## Check account, version, and network scope

1. Check Account Policy Gate in the policy report. If its state is restricted, use the reason to choose the next action:
   * For noAccount, wrongProvider, or orgNotApproved, confirm the required account and organization with the GitHub administrator. See [approved GitHub organizations](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).
   * For policyNotResolved, run Developer: Sync Account Policy, then regenerate the report. If it remains unresolved, collect the associated errors and investigate account-policy retrieval.

1. Check any minimum-version notice against the installed version. The managed-settings service can block AI features until the client meets its requirement, even when other editor features work. Have the software deployment team deliver an approved version that meets [the minimum requirement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

1. For unexpected update behavior, identify who performs the update. The built-in updater's policy does not govern package-manager or extension updates. Route the issue to the owner of the relevant update mechanism using [enterprise update guidance](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-updates.md).

1. For connection or certificate errors, identify the failing service and where the request originates. Ask the network team to check proxy routing, permitted destinations, and certificate trust on that device or execution host. Keep certificate validation in place.

1. If account and management checks pass but AI still fails, have the developer collect [AI network diagnostics](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) or follow the relevant [AI troubleshooting path](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md). Apply your organization's redaction requirements before sharing the output.
