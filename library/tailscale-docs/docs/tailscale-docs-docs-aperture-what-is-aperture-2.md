---
title: "What is Aperture?: What Aperture provides"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/what-is-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Aperture?: What Aperture provides."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-what-is-aperture-3.md
---

# What is Aperture?

> Source: https://tailscale.com/docs/aperture/what-is-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Aperture?: What Aperture provides.

## What Aperture provides

Because agent commands and LLM requests carry your identity and pass through Aperture, you get visibility and control that are hard to achieve when clients connect directly to providers.

* Centralized API key management. API keys stay in the [server configuration][docs-aperture-configuration], never on developer devices. Aperture injects the appropriate key for each request. When a key needs rotation, you update it in one place.

* Aperture Chat. [Aperture Chat][docs-aperture-chat] is a browser agent available at / or /chat. Connect machines from your tailnet to a task, and the agent runs commands on them with your access. You can also talk to models, connect your tools, and review your own activity. You do not need a separate client.

* Usage visibility and cost tracking. Aperture records the user, model, and token counts for each request. Users review their own [usage][docs-aperture-chat-usage]. Admins review [organization-wide usage][docs-aperture-admin-usage], [export data][docs-aperture-export-s3], and [set spending limits][docs-aperture-manage-spending].

* Adoption analytics. The admin dashboard's [Usage Overview page][docs-aperture-admin-usage] shows active users and usage patterns across the organization, including which teams use which tools and how often.

* Request and response capture. Aperture stores full request and response bodies for review. The capture system preserves headers, payloads, and tool use data. Configure a [retention policy][docs-aperture-retention] to control how long Aperture keeps capture data, and [export logs and events][docs-aperture-export-s3] to your SIEM (security information and event management) system for durable storage and review. For strict data-handling requirements, enable [zero data retention][docs-aperture-privacy] so Aperture never writes prompt or response content to disk.

## What Aperture provides (cont. 1)

* Guardrails. [Guardrails][docs-aperture-guardrails] inspect, modify, or block requests at the gateway level before they leave your network, and responses before they reach the client. Use cases include scrubbing personally identifiable information (PII) from prompts, restricting tool declarations, stopping unsafe tool calls, and enforcing content policies.

* Session debugging. Users can inspect their own [sessions and request captures][docs-aperture-chat-sessions]. Admins can use the admin dashboard's [Logs page][docs-aperture-admin-logs] to inspect sessions across the organization and review full request and response data.

* Outbound integrations. Aperture can proxy connections to external [MCP servers][docs-aperture-mcp-server] and HTTP APIs through [connectors][docs-aperture-connectors]. Connectors centralize authentication for external services, so individual users do not need separate API keys or OAuth tokens configured in their local tools. AI agents discover available connectors through the MCP tool list.

* Approved device provisioning. Through the [built-in tailnet connector][docs-aperture-built-in-connectors], an agent can connect a device to your tailnet on your behalf after you approve creation of a single-use, short-lived auth key. Tailscale binds the key to your user identity. By default, the device carries node attributes that identify it as Aperture-created (custom:createdByAperture) and AI-created (custom:createdByAI).
