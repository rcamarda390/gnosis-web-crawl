---
title: "Manage telemetry in enterprise environments: OpenTelemetry support for agent interactions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/telemetry.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage telemetry in enterprise environments: OpenTelemetry support for agent interactions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-telemetry.md
---

# Manage telemetry in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/telemetry.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage telemetry in enterprise environments: OpenTelemetry support for agent interactions.

## OpenTelemetry support for agent interactions

[Copilot Chat](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md) in VS Code can export traces, metrics, and events via [OpenTelemetry](https://opentelemetry.io/) (OTel) to give you real-time visibility into agent interactions, LLM calls, tool execution, and token usage. You can use this telemetry data with any OTel-compatible backend.

This export has separate configuration for its destination and for capturing prompt, response, tool, and identity data. Do not use TelemetryLevel as a substitute for configuring OTel export.

Follow [Manage OTel configuration for your organization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md) for managed deployment, and review the [security and privacy guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md) before collecting agent data.

## GDPR compliance

VS Code is designed to be GDPR compliant. When users disable telemetry, VS Code stops sending telemetry data going forward. For more information about GDPR and VS Code, see the [telemetry documentation](by-subject/vscode-docs/docs/vscode-docs-docs-configure-telemetry.md).

## Related resources

* [Enterprise policies reference](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) - Complete list of enterprise policies
* [Telemetry in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-telemetry.md) - Learn about telemetry data collection
* [Privacy statement](https://go.microsoft.com/fwlink/?LinkID=528096&clcid=0x409) - Microsoft privacy statement
