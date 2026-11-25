---
title: "Troubleshoot managed installations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Troubleshoot managed installations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting-2.md
---

# Troubleshoot managed installations

> Source: https://code.visualstudio.com/docs/enterprise/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot managed installations.

Use this guide as an endpoint administrator or help desk technician to determine whether a managed VS Code problem comes from policy delivery, conflicting controls, enforcement scope, account access, or connectivity. Collect evidence from the affected installation before changing your configuration.

## Choose a troubleshooting path

| Symptom | Start here |
|---------|------------|
| A policy is missing or has an unexpected value. | Check delivery and precedence. |
| The expected policy appears, but behavior differs. | Check enforcement scope. |
| AI is unavailable, sign-in fails, or a connection fails. | Check account, version, and network scope. |
| An update is blocked or occurs despite an update policy. | Check account, version, and network scope. |
| The cause remains unclear or needs another team's action. | Prepare an escalation. |

## Capture the policy state

1. Record the affected operation, expected result, actual result, and time of failure. Identify the application, release channel, operating system, and installation type. For agent problems, also record the session's harness and where its commands run.

1. In the affected installation, open the Command Palette (kb(workbench.action.showCommands)) and run Developer: Policy Diagnostics.

1. Review System Information, Applied Policy, Non-applied Policy, and Account Policy Gate. Record the relevant policy name, reported value, source, and any gate reason. See [the policy report fields](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md).

1. Run Developer: Show Logs, select Window, and look for errors around the failure time, including policy parsing or retrieval errors.

> [!CAUTION]
> Policy reports can contain account identifiers, authentication and session information, and extension access details. Review and redact reports and logs before sharing them. Preserve only the evidence needed to investigate the problem.

The report is a snapshot of the policy state observed by that installation. It helps establish delivery and policy resolution, but does not prove runtime enforcement on another host or the telemetry behavior of third-party extensions.

## Check delivery and precedence

Use these checks when a policy is absent or the reported value differs from your intended configuration.

1. Confirm which system owns the control: device management, Copilot enterprise-managed settings, or GitHub organization settings. These use different delivery paths, even when the same MDM tool deploys them. See [management solutions and scope](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

1. For a device policy, check the management assignment and delivery status for the affected device or user. Compare the deployed policy name, value type, and product target with the [platform deployment instructions](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md). Confirm that the installed release supports the policy.

1. If delivery succeeded but the policy is not applied, check the deployed payload for syntax errors and the Window log for parsing errors. For device policies, use policy names rather than editor setting IDs. After the device receives a correction, restart the application and regenerate the report.

1. If the value is applied but unexpected, compare its reported source with the intended source. Follow [the precedence rules](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), including the keys that combine restrictions. Don't assume that the device-policy value wins over an enterprise-managed value for the same control.

1. For an unexpected server-managed value, ask the Copilot administrator to check team membership and mapped configuration files. Follow [managed-settings verification](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

Correct the configuration in the system that owns it. Changing a developer's user or workspace settings does not override an enforced policy.
