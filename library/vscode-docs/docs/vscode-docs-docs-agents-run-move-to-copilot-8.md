---
title: "Move from the Local to the Copilot harness: How do approvals, local sandboxing, and cloud sandboxes differ?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: How do approvals, local sandboxing, and cloud sandboxes differ?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-7.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: How do approvals, local sandboxing, and cloud sandboxes differ?.

## How do approvals, local sandboxing, and cloud sandboxes differ?

These controls solve different problems:

| Control | What it does |
|---------|--------------|
| [Approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) | Determine whether an action can run automatically or needs your confirmation. Approving a command doesn't isolate it. |
| [Local sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) | Restricts the file system and network access of supported processes on the execution host. It doesn't move the task to another machine. |
| [Cloud sandbox](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) | Runs the agent, code, and tools in a managed cloud environment rather than on your development machine. The agent can still affect that workspace and services it has permission to access. |

Use the protections appropriate to the task. Neither approvals nor a separate execution environment removes the need to review the agent's changes and access.

With Manual permissions, choose Allow Once to approve only the current action. For broader access, review the [scope shown in the confirmation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

## Will our existing OpenTelemetry monitoring still work?

OpenTelemetry is available for both Local and Copilot harness sessions, including supported managed export configuration. You don't need to stay on the Local harness feature(local-harness) to export agent activity to an OTel collector.

Verify the exporter destination, capture settings, and attributes your dashboards depend on after the switch. See [monitor agent usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md) for configuration and coverage details.

## Troubleshoot a transition blocker

* If the Copilot harness or a model is unavailable, check account access, the installed version, and organization restrictions in [AI troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).
* If a customization or MCP tool is missing, use the [customization migration FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).
* If a command is blocked or sandboxed tools fail to start, inspect /sandbox policy and follow [sandbox troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). Don't turn off enforcement as the first troubleshooting step.

If a workflow still fails, use the appropriate reporting or support channel:

* Organization policy or rollout help: Contact your organization's AI enablement or IT support team. They can review the deployed configuration and any temporary exception.
* Product bugs or compatibility gaps: [Report an unresolved issue](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) through the VS Code Issue Reporter. The reporting guide explains how to include diagnostic evidence safely.
* Assistance from GitHub Support: Copilot Business and Copilot Enterprise customers can [open a support ticket](https://docs.github.com/en/support/contacting-github-support/creating-a-support-ticket). Use that support channel rather than posting private organization details in a public issue.

Include the product version, source and destination harnesses, operating system, execution environment, and minimal reproduction. Describe the missing capability and expected result. Remove credentials, private code, and sensitive policy details before sharing logs or configuration publicly.

## Related resources

* [Approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md)
* [AI security considerations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)
