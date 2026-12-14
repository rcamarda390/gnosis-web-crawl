---
title: "MCP Tool Filtering: Example Scenario"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/mcp-tools.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use MCP Tool Filtering: Example Scenario."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md
  - by-subject/bifrost/features/bifrost-features-governance-mcp-tools-2.md
---

# MCP Tool Filtering

> Source: https://docs.getbifrost.ai/features/governance/mcp-tools.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use MCP Tool Filtering: Example Scenario.

## Example Scenario

Available MCP Clients & Tools:

* billing-client: with tools [create-invoice, check-status]
* support-client: with tools [create-ticket, get-faq]

> [tab] VK with Full Access
>
> Configuration:
>
> * billing-client -> Allowed Tools: [*] (wildcard)
> * support-client -> Allowed Tools: [*] (wildcard)
>
> Result:
> A request with this Virtual Key can access all four tools: create-invoice, check-status, create-ticket, and get-faq.

> [tab] VK with Partial Access
>
> Configuration:
>
> * billing-client -> Allowed Tools: [check-status]
> * support-client -> Not configured, and not marked Allow by Default
>
> Result:
> A request with this Virtual Key can only access the check-status tool. All other tools are blocked. If support-client were marked Allow by Default instead, both create-ticket and get-faq would also be reachable, but only while support-client stays unconfigured on this key: an explicit configuration for it, even one that omits get-faq, would take precedence and keep that tool blocked regardless of the Allow by Default setting.

> [tab] VK with No Tools
>
> Configuration:
>
> * billing-client -> Allowed Tools: [] (empty list)
> * support-client -> Not configured, and not marked Allow by Default
>
> Result:
> A request with this Virtual Key cannot access any tools. All tools from all clients are blocked. If support-client were marked Allow by Default instead, its tools would still be reachable despite billing-client's empty list: Allow by Default is decided per client and does not depend on what other clients on the same key are configured with.

## Example Scenario (cont. 1)

> [!NOTE]
>
> When a Virtual Key has MCP configurations, Bifrost enforces the allow-list at both inference time and MCP tool execution time. Auto-injection of the x-bf-mcp-include-tools header is skipped if the caller already provides it or if disable_auto_tool_inject is enabled - but the VK's restrictions are always applied regardless. You can still use the x-bf-mcp-include-clients header to filter MCP clients per request.
