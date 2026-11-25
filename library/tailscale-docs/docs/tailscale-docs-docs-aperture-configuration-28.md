---
title: "Aperture configuration reference: connectors (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: connectors (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-27.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-29.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: connectors (cont. 1).

## connectors (cont. 1)

| Field         | Type             | Required | Default    | Description                                                                                                                                                                                                                                                                              |
| ------------- | ---------------- | -------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| protocol    | string           | Yes      | N/A        | How Aperture communicates with the upstream. One of "mcp" or "http".                                                                                                                                                                                                                 |
| url         | string           | No       | N/A        | Endpoint URL of the upstream server. Aperture warns if url is missing but still loads the configuration.                                                                                                                                                                               |
| provider    | string           | No       | "Custom" | Provider identifier. Set automatically when using a verified connector from the registry (for example, "Salesforce", "Atlassian", "Slack"). Controls whether the connector appears in the "verified" or "custom" category in the admin dashboard.                                  |

## connectors (cont. 2)

| Field         | Type             | Required | Default    | Description                                                                                                                                                                                                                                                                              |
| ------------- | ---------------- | -------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| description | string           | No       | ""       | Human-readable label displayed in the Aperture UI. For granted HTTP connectors, aperture_list_connectors also returns it to permitted users.                                                                                                                                           |
| context     | string or JSON   | No       | N/A        | Prompt or context information for a connector. Accepts a plain string or arbitrary JSON object. For granted HTTP connectors, aperture_list_connectors returns it to permitted users.                                                                                                   |
| labels      | array of strings | No       | []       | Flat labels that group the connector for access control. A grant pattern of label:<name> matches every connector carrying that label. Each label must match [a-zA-Z0-9][a-zA-Z0-9._-]*. The label system is reserved for built-in connectors and is stripped from user connectors. |
