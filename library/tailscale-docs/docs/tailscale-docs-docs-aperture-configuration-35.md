---
title: "Aperture configuration reference: database (cont. 7)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: database (cont. 7)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-34.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-36.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: database (cont. 7).

## database (cont. 7)

| Field            | Type    | Default        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| :--------------- | :------ | :------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| purge          | array   | ["captures"] | Categories of content to remove. An omitted or empty list defaults to ["captures"]. A non-empty list must include "captures" and cannot contain duplicates. ["captures"] removes request and response bodies, headers, and raw bodies but keeps tool use data. ["captures", "tools"] also removes tool use data.                                                                                                                                                                                                                    |

## database (cont. 8)

With duration: "0" and require_export: false, Aperture does not store captured request and response bodies, headers, or raw HTTP bytes. This applies even if save_raws or keep_encrypted_blobs is enabled or response JSON parsing fails. This does not depend on the purge list. To also omit captured tool data, add "tools" to purge.

When you save, Aperture rejects malformed or negative durations and non-zero durations outside the range of 1 hour to 3650 days. A valid duration longer than your gateway's default retention period still saves, but Aperture applies the default instead. For example, with a one-year default, "730d" results in an effective retention period of one year.

Aperture removes captured content while keeping capture metadata, session records, usage metrics (token counts, model, cost estimate, duration, and status code), and separately indexed header values. Usage analytics and header filtering remain available after Aperture removes captured content. Capture retention does not delete Aperture Chat conversation history. Other lifecycle rules or user actions can affect data outside capture retention.

> Warning:
>
> An omitted or empty duration uses the default retention period, not an unlimited one. That default is one year unless Tailscale configured a different default for your gateway. It is also the maximum: Aperture shortens a longer duration to the default. If require_export is true, Aperture keeps local captured content until export succeeds, even past the retention period. Contact your Tailscale account manager to confirm your gateway's default retention period.

> Note:
>
> For step-by-step guidance on zero retention for captured content, refer to [Configure zero-retention mode][docs-aperture-zero-retention]. For an overview of retention, redaction, and independent Chat and hook data handling, refer to [Privacy and data retention][docs-aperture-privacy].

#### database.headers fields
