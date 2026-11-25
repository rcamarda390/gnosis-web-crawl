---
title: "Guardrails: Guardrails and connector traffic"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/guardrails.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Guardrails: Guardrails and connector traffic."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-guardrails.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-guardrails-2.md
---

# Guardrails

> Source: https://tailscale.com/docs/aperture/guardrails.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Guardrails and connector traffic.

## Guardrails and connector traffic

Guardrails fire on LLM requests sent to upstream providers. They do not fire on:

* Outbound [MCP tool calls][docs-aperture-connectors]: When an LLM response triggers a tool call to a registered MCP server, Aperture executes the tool call directly. The pre_request hook does not intercept this outbound call.
* HTTP connector proxy requests: Requests routed through /v1/connectors/{id}/ bypass the guardrail pipeline entirely.

A guardrail *can* inspect the LLM request that declares available tools (the tools array in the request body) and can block or modify that request before it reaches the provider. However, the guardrail does not intercept the subsequent outbound call when the LLM invokes one of those tools.

This distinction matters for security policy: guardrails enforce policy at the LLM provider boundary, not at the MCP or connector boundary. If you need to control which tools are available to an LLM, use [MCP grants][docs-grant-mcp-tool-access] to limit which tools Aperture exposes, rather than relying on guardrails to filter tool declarations from request bodies.

## Next steps

* [Set up a guardrail][docs-set-up-guardrails] to configure a PII-scrubbing guardrail end-to-end.
* [Integrate Highflame with Aperture][docs-integrate-highflame] for an integration that provides both pre-request enforcement and post-response observability through the same endpoint.
* Review the [hooks configuration reference][docs-configuration-hooks] for the full list of hook fields, response formats, tool call edits, streaming behavior, and chain ordering.
* [Reduce Aperture token costs with tsheadroom][docs-reduce-token-costs] for a worked example of a pre_request guardrail that compresses bulky LLM request bodies with no client changes.

[docs-aperture-connectors]: /docs/aperture/connectors

[docs-configuration-block-responses]: /docs/aperture/configuration#block-and-failure-responses

[docs-configuration-edit-tool-calls]: /docs/aperture/configuration#edit-tool-calls

[docs-configuration-hooks]: /docs/aperture/configuration#hooks

[docs-grant-mcp-tool-access]: /docs/aperture/how-to/grant-mcp-tool-access

[docs-integrate-cerbos]: /docs/aperture/integrate/cerbos

[docs-integrate-highflame]: /docs/aperture/integrate/highflame

[docs-integrate-oso]: /docs/aperture/integrate/oso

[docs-reduce-token-costs]: /docs/solutions/reduce-aperture-token-costs-with-tsheadroom

[docs-set-up-guardrails]: /docs/aperture/how-to/set-up-guardrails

[docs-troubleshooting-guardrails]: /docs/aperture/troubleshooting#requests-blocked-or-changed-by-a-guardrail
