---
title: "Aperture configuration reference: database (cont. 9)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: database (cont. 9)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-35.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-37.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: database (cont. 9).

## database (cont. 9)

Aperture stores captured request and response headers in compressed form. The headers section specifies which headers Aperture indexes for filtering by presence or value. These filters are available on:

* User Dashboard at /admin/dashboard
* Usage Overview at /admin/adoption
* Model Activity at /admin/adoption/model-activity
* Agent Activity at /admin/adoption/agent-activity
* Logs at /admin/logs
* Tool Use at /admin/tool-use

Aperture retains indexed header values past the capture retention period. With write-time zero retention, Aperture writes no new header index values, including configured filterable headers.

| Field        | Type  | Default | Description                                                                                                                                                                                                                                       |
| :----------- | :---- | :------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| filterable | array | []    | Objects describing the request and response headers to index by name and value. An empty array builds no header indexes. Edit this list under Stored filterable headers on Administration > Reporting at /admin/settings/reporting. |

Each filterable entry has these fields:

## database (cont. 10)

| Field           | Type    | Description                                                                                                                                                                                                                                                                                                                                                                     |
| :-------------- | :------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| name          | string  | Required. Header name to index. Case-insensitive, and applied to both the request and response hops.                                                                                                                                                                                                                                                                            |
| redact_values | boolean | Optional, defaults to false. When true, Aperture stores only the header's presence, never its value. The header supports Present matching, but not Contains or Is exactly. Use it for headers whose values must not be stored durably. Set this field on Administration > Configuration. The Reporting page honors this field but does not edit it. |

Aperture builds no header indexes until you list at least one header. Only the headers you list are indexed. Other headers remain available only in retained captures.

Indexing a header does not grant access to filter by it. Users, including admins, need a grant that assigns the header through [filterable_headers][ar-grant-capability-fields]. They can then use it as a filter on any dashboard page that supports filtering.
