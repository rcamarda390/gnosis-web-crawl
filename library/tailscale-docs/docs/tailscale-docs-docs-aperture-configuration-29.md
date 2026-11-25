---
title: "Aperture configuration reference: connectors (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: connectors (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-28.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-30.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: connectors (cont. 3).

## connectors (cont. 3)

| Field         | Type             | Required | Default    | Description                                                                                                                                                                                                                                                                              |
| ------------- | ---------------- | -------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| auth        | object           | No       | N/A        | Authentication configuration. Dispatched by the type field.                                                                                                                                                                                                                            |

#### Connector ID rules

Connector IDs must match the pattern [a-zA-Z][a-zA-Z0-9]* (letters and digits only, starting with a letter). Connector IDs cannot contain underscores or hyphens because the MCP wire format reserves these as separators: underscores separate the connector ID from the tool name (snowflake_query), and hyphens separate the connector ID from resource URIs (snowflake-resource://...).

Valid IDs: github, snowflake, analyticsV2. Invalid IDs: my-mcp (hyphen), github_api (underscore), 2fast (starts with digit).

The IDs tailscale, internal, and aperture are reserved and cannot be used as connector IDs. The aperture ID is used by the built-in system connector.

The restriction on hyphens may be relaxed in a future release. Treat the letters-and-digits rule as current behavior, not a permanent guarantee. Refer to the [connectors reference][docs-aperture-connectors-reference] for the full ID rules.

#### Auth types

## connectors (cont. 4)

The auth object's type field selects the authentication scheme. The following table describes the available auth types:

| Type                        | Required fields                           | Description                                                                                                                                                                                                                                     |
| --------------------------- | ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| bearer_token              | secret                                  | Static Authorization: Bearer <secret> header.                                                                                                                                                                                                 |
| api_key                   | secret, name, in                    | Credential injected as a named header or query parameter. in must be "header" or "query".                                                                                                                                                 |
| basic                     | username, password                    | HTTP Basic authentication.                                                                                                                                                                                                                      |
| oauth2_client_credentials | client_id, client_secret, token_url | Machine-to-machine OAuth 2.0 token. Auto-refreshed. Optional scopes array.                                                                                                                                                                    |
