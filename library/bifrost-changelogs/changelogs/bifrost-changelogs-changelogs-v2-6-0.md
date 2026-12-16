---
title: "v2.6.0"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-2.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0.

> v2.6.0 changelog - 2026-11-19

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.6.0
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.6.0
> docker run -p 8080:8080 maximhq/bifrost:v2.6.0
> ```

Bifrost(HTTP)

2.6.0

## Upgrade notes

Bedrock with VPC private DNS - Before upgrading from v2.5.x, set network_config.allow_private_network to true on the Bedrock provider if you reach it through an AWS VPC interface endpoint (PrivateLink) with private DNS. The Bedrock HTTP client now blocks private IPs by default, including when the default regional Bedrock hostname resolves to a private IP. Without the setting, inference requests can return HTTP 502 with connection to private IP ... is not allowed while /health continues to pass.

## 🔒 Security

* Go 1.27.4 - Security release with fixes to net/http (a possible HTTP server crash, CVE-2026-97054), cgo, the go command, the compiler and the linker. Bifrost now builds with Go 1.27.4, and the Docker images (Dockerfile, Dockerfile.local, Dockerfile.redhat) move to golang:1.27.4-alpine3.24. Custom Go plugins must be rebuilt with Go 1.27.4 to load.
* Dependency security updates - golang.org/x/net 0.62.0 (CVE-2026-78661 excessive resource use parsing HTML, CVE-2026-97045 incorrect HTML rendering), github.com/klauspost/compress 1.20.3 (CVE-2026-116591 crash processing compressed data) and github.com/andybalholm/brotli 1.2.8 (CVE-2026-111497 excessive memory use decompressing data).

## ✨ Features

* Model Routers - Named model routers classify each request into SIMPLE, MEDIUM or COMPLEX with a semantic, decision-model or LLM classifier, and send each tier to its own weighted provider/model/key targets with fallbacks. A router takes the requests its routing matches (global, team, customer, virtual key or user scope, an optional CEL condition and a priority) after the routing rules run. Routers are managed from the new Routers section in the dashboard, under /api/routing/model-routers, or in config.json, and request logs record which router routed each request. The existing Complexity Router config keeps filling complexity_tier for routing rules unchanged, and the router page warns about routing rules that still read complexity_tier
* Complexity Router Phrase Suggestions - A model router can sample its traffic, cluster it on a schedule within a spend budget and suggest phrases for each tier. The suggestions view shows their impact on past traffic, adds accepted phrases to the router, backfills its window from existing logs, and can classify a test statement against the router's tiers. Runs can also be started on demand through the API. The dashboard view is behind a feature flag
* Bifrost MCP Server - POST /v1/mcp serves Bifrost's own HTTP API as MCP tools, so MCP clients such as Claude Code can manage a gateway and call its inference routes. Every tool call runs through the same auth and permission checks as a direct /api request. Configured with client.bifrost_url, client.bifrost_mcp_allow_writes (reads only by default) and framework.pricing.openapi_url, or BIFROST_MCP_SPEC for air-gapped installs
