---
title: "Troubleshoot managed installations: Prepare an escalation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Troubleshoot managed installations: Prepare an escalation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting-2.md
---

# Troubleshoot managed installations

> Source: https://code.visualstudio.com/docs/enterprise/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot managed installations: Prepare an escalation.

## Prepare an escalation

Include the following in an internal support request:

* The failed operation, expected and actual results, failure time and time zone, and minimal reproduction steps.
* The application version and channel, operating system, installation type, and affected client. For agent issues, include the harness and execution-host type.
* The relevant policy names, reported values and sources, account gate state and reason, and redacted log excerpts.
* The scope of impact: one device, an assigned group, an account, a client, or an execution environment. Include a working comparison if one is available.
* The checks already completed and their results, including any approved configuration changes.

Route the request according to the evidence:

| Evidence | Responsible team and next action |
|----------|----------------------------------|
| Missing assignment, failed device delivery, or invalid device-policy payload. | Device management: inspect targeting, deployment status, and payload format. |
| Unexpected managed source, team override, account gate, or service-side access restriction. | GitHub or Copilot administration: inspect the account, membership, and managed configuration. |
| Required client version is not deployed. | Software deployment: reconcile the approved release with the service requirement. |
| Proxy, destination, or certificate errors. | Network support: inspect the request path and trust configuration on the originating host. |
| Expected policy is delivered, but a supported control fails in a reproducible case. | Help desk or platform support: escalate to the product support channel with redacted diagnostics and reproduction steps. |

Do not attach complete diagnostic reports to public issues without reviewing and redacting them. Share sensitive evidence only through your organization's approved support channel.

## Next steps

After resolving the issue, repeat the affected operation and verify the intended restriction. For rollout changes, return to your [deployment pilot](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) before expanding the assignment.
