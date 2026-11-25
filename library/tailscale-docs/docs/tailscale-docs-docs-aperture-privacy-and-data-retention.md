---
title: "Privacy and data retention"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/privacy-and-data-retention.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Privacy and data retention."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-privacy-and-data-retention-2.md
---

# Privacy and data retention

> Source: https://tailscale.com/docs/aperture/privacy-and-data-retention.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Privacy and data retention.

Last validated Nov 10, 2026

\[Missing snippet: aperture\_terms.mdx]

Aperture captures the full request and response body and headers, which include tool use data alongside usage metrics such as token counts, model, and estimated cost. This topic covers controls for where captured data is stored, how long it persists, where request content leaves Aperture, and how Aperture gateway data is handled when you decommission an Aperture gateway. Retention settings apply to request and response bodies, not to usage metrics, so reporting and analytics stay available after Aperture purges request bodies.

## Control retention

Configure how long Aperture keeps captured request and response bodies before it purges them, or enable zero data retention so bodies are never written to disk. The retention fields (duration, purge, and require_export) are documented in the [database configuration reference][docs-retention].

[Configure zero-retention mode](https://tailscale.com/docs/aperture/how-to/configure-zero-retention) — Configure Aperture to not store captured prompt and response content on disk, and learn which Chat and hook data the setting does not cover.

## Export and archive usage data

Export captured usage data to S3-compatible storage for long-term retention and archiving. You can require export before Aperture purges local captures, so no records are lost when retention expires.

[Export usage data to S3](https://tailscale.com/docs/aperture/how-to/export-usage-data-to-s3) — Configure Aperture to export LLM usage data to an Amazon S3 bucket for analysis, archiving, and long-term retention.

[Observe and export AI usage](by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-observe-and-export.md) — Review your own Aperture usage in Chat or use the admin dashboard to inspect and export organization-wide activity.

## Control third-party data egress

Control how request content leaves Aperture:

* [Guardrails][docs-guardrails] inspect, modify, or block requests before they reach the provider, and responses before they reach the client.
* [Connectors][docs-connectors] centralize authentication and proxy outbound calls to external MCP servers and HTTP APIs.
* [Integrations][docs-integrate] forward request and usage data to external enforcement and observability tools.

## Decommission an Aperture gateway and delete data

You can decommission a managed Aperture gateway at any time directly from the admin console without contacting Tailscale Support. Doing so does not delete it immediately. Instead, the data is retained for a 7-day grace period before Aperture deletes it. If you deleted your gateway by accident and the grace period hasn't passed, [contact Tailscale Support][co-contact-support] to restore it. After the grace period, you cannot recover the deleted gateway.

## Delete an Aperture gateway

To delete a managed gateway:

1. Open the Aperture admin console.
2. In the bottom-left corner of the sidebar, select Delete your gateway.
3. Confirm the deletion in the confirmation dialog.

> Note:
>
> The Aperture gateway must be connected to your tailnet for self-service deletion. If your gateway has lost connection to your tailnet or the node is no longer accessible, [contact Tailscale Support][co-contact-support] to reconnect the gateway or assist with manual deletion.
