---
title: "v2.7.0"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.7.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.7.0."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-7-0-2.md
---

# v2.7.0

> Source: https://docs.getbifrost.ai/changelogs/v2.7.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.7.0.

> v2.7.0 changelog - 2026-11-27

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.7.0
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.7.0
> docker run -p 8080:8080 maximhq/bifrost:v2.7.0
> ```

Bifrost(HTTP)

2.7.0

## ✨ Features

* Gemini Interactions API - Gemini and Vertex serve Responses requests through Google's Interactions API when a request sets previous_response_id, sets background: true, names an agent such as Deep Research, or uses a Google-run tool_search, with retrieve, cancel and delete. The /genai integration adds typed /interactions routes in the Gemini and Vertex path shapes: native for Google, translated for other providers, so governance, logging, pricing and fallbacks apply. A run is billed once, and reads or cancels of a finished run carry no cost
* Per-Key and Per-Alias Service Tier - A key or a key alias can set service_tier. It is sent on chat completions and Responses requests in place of the request's own tier, and an alias's tier overrides its key's. A spare weight-0 key set to priority can then serve Priority traffic only when rotation reaches it
* MCP OAuth Client Credentials - New client_credentials auth type for upstream MCP servers. Bifrost mints one shared token with the OAuth client credentials grant (client_secret_basic, client_secret_post or private_key_jwt), caches it per client and backs off on a refused credential. Set from the MCP client form, config.json or Helm
* MCP AWS SigV4 Auth - New aws_sigv4 auth type for upstream MCP servers. Bifrost signs each request with its own AWS identity from the default credential chain, with an optional assumed role, to reach IAM-protected servers such as Amazon Bedrock AgentCore Gateway. Set from the MCP client form, config.json or Helm
* MCP OAuth on Several Hostnames - oauth2_server_config.browser_base_url sets the host that users' browsers open for the consent and device flow pages, for MCP clients that reach Bifrost on a hostname browsers cannot resolve. additional_issuer_urls (up to 10) lets one instance act as the OAuth issuer on other hostnames. Both are editable under Security settings

## ✨ Features (cont. 1)

* MCP Progress Notifications - The /mcp gateway relays upstream notifications/progress on tools/call to a caller that sends a _meta.progressToken, under the caller's own token and ahead of the result
* MCP Session Connect - POST /api/mcp/sessions/connect lets a signed-in user start their own sign-in to a per-user OAuth or per-user headers MCP client, and returns them to the page where the sign-in started. Revoke and refresh on another user's session need the matching permission
* Relay Async Jobs - A relay route can declare a job for APIs such as AWS Textract that start background work and report the price only when it finishes. Bifrost polls the job, charges it once when it ends, and relays callers' own status checks free with no extra route. Relay Logs show how each job ended, including unpriced and untracked jobs, and settled costs reach OTel and Prometheus. Set up from one sheet in the dashboard, config.json, the relays API or Helm
* Relay Enforced Body Fields - body_overrides on a relay or a route forces JSON fields into every request body, whatever the caller sent. A route's value replaces the relay's, and inherit_body_overrides: false leaves the relay's fields out of a route. The usage preview prices the body the relay sends
* Relay Route Matching - A route path can hold one `**` in the middle, such as `/jobs/**/status`. Routes are tried most specific first instead of in list order, and the dashboard lists them in that order
  > [!NOTE]
  >
  > A broad route no longer shadows a narrower one by sitting above it. A wildcard segment never matches . or .., and a dot-segment path that matches no route is refused.
* OpenAI Prewarm and Background Options - Responses requests accept prompt_cache_options.prewarm, prompt_cache_options.comparison_response_id and background_options as typed fields. A prewarm request gets its own semantic cache key
