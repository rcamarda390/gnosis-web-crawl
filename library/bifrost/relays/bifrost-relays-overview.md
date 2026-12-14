---
title: "Relays"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Relays."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-overview-2.md
---

# Relays

> Source: https://docs.getbifrost.ai/relays/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Relays.

> Send calls to non-LLM APIs (search, OCR, speech, translation) through Bifrost, with one stored credential, per-call pricing, virtual-key access and logs.

Your application probably calls more than LLMs. It may search the web, read text out of a PDF, turn text into speech or translate a message. Each of those APIs needs its own secret, costs money per call and usually sits outside the budgets you already set up for model usage.

A relay puts one of those APIs behind Bifrost. You register the API once with its base URL and secret. Your application then calls /relay/<name>/... on Bifrost with a virtual key, and Bifrost forwards the call to the API, signs it in with the stored secret, prices it and records it.

The Relays page with a web-search relay selected and its list of routes

## How it works

```mermaid theme={null}
flowchart LR
    App["Your application<br/>sends x-bf-vk"] -->|"POST /relay/web-search/search"| Bifrost["Bifrost"]
    Bifrost -->|"POST https://api.example.com/search<br/>with the stored API key"| API["Upstream API"]
    Bifrost -.-> Log["Relay Logs, budgets<br/>and rate limits"]
```

On every call, Bifrost does five things:

1. Sends it to one fixed address. The call goes to the relay's base URL plus the path the caller asked for. A caller cannot point it at any other host.
2. Signs in for you. Credential headers the caller sends (Authorization, x-api-key and similar) are removed, and the relay's stored credential is added instead. Your application never holds the API's key.
3. Allows only the operations you listed. Each operation you expose is a route, such as POST /search. A call that matches no route is refused, unless Relay Any Path is on.
4. Checks access and limits. The caller's virtual key must be allowed to use the relay, and its budgets and rate limits must have room left. This requires a credential: with client.enforce_auth_on_inference off, a call with no credential at all is forwarded without this check.
5. Prices and records the call. Bifrost works out the cost from the pricing you set, charges it to the caller's budgets and writes a row to Relay Logs.

Calls to non-LLM APIs then follow the same rules as your model traffic: one place to manage secrets, one set of budgets, one set of logs.

## What a relay is not

A relay forwards plain HTTP requests. It does not translate formats, pick between keys or fall back to another API. Use the feature that matches the job:

| You want to | Use |
| - | - |
| Call an LLM through one API, with fallbacks and model budgets | [Providers](by-subject/bifrost/providers/bifrost-providers-supported-providers-overview.md) |
| Let a model call tools | [MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-overview.md) |
| Put an A2A agent behind Bifrost | [Agent Gateway](by-subject/bifrost/features/bifrost-features-agent-gateway-overview.md) |
| Put any other HTTP API behind Bifrost, priced and governed | Relays |

## Quick start

1. Create the relay

Give it a name, the API's base URL and its secret. See [Create a relay](by-subject/bifrost/relays/bifrost-relays-configuration.md).

2. Add routes

List the operations callers may use, such as POST /search, or import them from an OpenAPI file. See [Routes](by-subject/bifrost/relays/bifrost-relays-routes.md).

3. Set the price

Set a fee per call, a price per unit, or both, and check it with Test Pricing. See [Pricing](by-subject/bifrost/relays/bifrost-relays-pricing.md).

4. Give a virtual key access

Add the relay under Relay access on the virtual key. See [Virtual keys: relay access](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md).

5. Send a request

Call /relay/<name>/<path> with the virtual key in x-bf-vk. The reply is the upstream API's reply, unchanged. See [Relay a POST request](https://docs.getbifrost.ai/api-reference/relays/relay-a-post-request.md) in the API reference.
