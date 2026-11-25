---
title: "Aperture configuration reference: database (cont. 5)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: database (cont. 5)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-33.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-35.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: database (cont. 5).

## database (cont. 5)

| Field            | Type    | Default        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| :--------------- | :------ | :------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| duration       | string  | ""           | How long to keep captured content before deleting it, such as "30d" or "720h". An empty string uses your gateway's default retention period, which is one year unless Tailscale configured a different default. The default is also the longest period Aperture applies. If you set a longer non-zero duration, Aperture uses the default instead. Non-zero values must be between 1 hour and 3650 days. Set to "0" for zero retention without export gating. The default limits only longer durations, so "0" always takes effect. |

## database (cont. 6)

| Field            | Type    | Default        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| :--------------- | :------ | :------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| require_export | boolean | false        | When true, Aperture removes local captured content only after successfully exporting the capture to an Amazon S3-compatible endpoint. Aperture keeps captures that have not yet been exported, regardless of duration. A successful export does not guarantee immediate removal.                                                                                                                                                                                                                                                        |
