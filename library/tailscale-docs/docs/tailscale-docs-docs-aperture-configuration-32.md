---
title: "Aperture configuration reference: database (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: database (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-31.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-33.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: database (cont. 1).

## database (cont. 1)

| Field                  | Type    | Default | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------- | ------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| save_raws            | boolean | false | Saves original HTTP request and response bytes before JSON parsing alongside parsed JSON captures. When false, Aperture discards raw bodies for valid JSON responses. It retains raw bytes for responses that fail JSON parsing unless zero retention is configured (duration: "0", require_export: false). Turning this off does not remove raw bodies that Aperture already saved. The retention policy removes them.                                                                                                                                         |

## database (cont. 2)

| Field                  | Type    | Default | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ---------------------- | ------- | ------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| keep_encrypted_blobs | boolean | false | Aperture normally replaces provider-encrypted thinking-block signatures, web search encrypted content, citation indices, and encrypted response items with placeholders in parsed captures. Set to true to keep these fields for debugging or replay until the retention policy removes their captured content. This setting does not redact raw HTTP bodies, which can contain the original encrypted values when save_raws is enabled or response JSON parsing fails. Zero retention (duration: "0", require_export: false) does not store captured bodies. |
