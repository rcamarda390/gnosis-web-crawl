---
title: "Configuration: PUT /api/config: request body (cont. 10)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 10)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-13.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-15.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 10).

## PUT /api/config: request body (cont. 10)

  - a2a_external_client_url: one of: string, object. Bifrost's public base URL for the Agent Gateway, used in served agent cards and push-notification callback URLs. Required to enable Agent Gateway protocol endpoints. When unset, agent traffic is rejected while management APIs remain available. Supports env var syntax: "env.MY_VAR".
    - variant 2: object
      - value: string
      - ref: string
      - type: string. One of: plain_text, env, vault
      - env_var: string
      - from_env: boolean
  - skills_external_client_url: one of: string, object. Public base URL for Skills Repository marketplaces. Required to enable Claude Code and Codex marketplace serving; skill management and downloads remain available when unset. Supports env var and vault references.
    - variant 2: object
      - value: string
      - ref: string
      - type: string. One of: plain_text, env, vault
      - env_var: string
      - from_env: boolean
  - mcp_client_metadata_url: one of: string, object, null. Full HTTPS URL where you host Bifrost's Client ID Metadata Document, for upstream MCP servers that cannot reach Bifrost. Bifrost presents it as its client_id. Publish the document served at /api/oauth/client-metadata.json there unchanged: its client_id must equal this URL with the scheme and host lowercased and a default :443 port removed, the form Bifrost presents, and its redirect_uris keep Bifrost's callback under mcp_external_client_url. Unset, the document is served under mcp_external_client_url. Must have a path, and no query or fragment. Send null to clear it. Supports env var syntax ("env.MY_VAR").
    - variant 2: object
      - value: string
      - ref: string
      - type: string. One of: plain_text, env, vault
      - env_var: string
      - from_env: boolean

## PUT /api/config: request body (cont. 11)

  - mcp_oauth_client_name: string or null. Name Bifrost presents as its client_name to upstream MCP authorization servers, in its Client ID Metadata Document and in dynamic client registration. At most 255 bytes of UTF-8, with no control characters. Empty or null restores the default, "Bifrost MCP Gateway"; left out of an update, the stored value is kept. A dynamic registration keeps the name it was made with, and a copy of the document hosted at mcp_client_metadata_url must be published again after a change.
  - mcp_oauth_client_uri: string or null. HTTPS URL of the page Bifrost presents as its client_uri to upstream MCP authorization servers. At most 512 bytes, with no userinfo or fragment. Empty or null restores the default: the Client ID Metadata Document uses mcp_external_client_url, or the URL the document was requested on when that is unset too, and dynamic client registration sends none. Left out of an update, the stored value is kept.
  - mcp_oauth_logo_uri: string or null. HTTPS URL of the logo Bifrost presents as its logo_uri to upstream MCP authorization servers, which load it on their consent page. At most 512 bytes, with no userinfo or fragment. Empty or null restores the default, where none is sent; left out of an update, the stored value is kept.
  - mcp_external_client_url: one of: string, object. Public base URL Bifrost uses as the redirect_uri when acting as an OAuth client to upstream MCP servers (Notion, Jira, etc.). Set when Bifrost's callback endpoint is reached via a different URL than its server-side metadata. Supports env var syntax ("env.MY_VAR").
    - variant 1: string. Plain URL or env var reference (e.g. "env.MY_VAR")
    - variant 2: object
      - value: string
      - env_var: string
      - from_env: boolean
