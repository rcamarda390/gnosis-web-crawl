---
title: "Troubleshooting"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting-2.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/features/agent-gateway/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting.

> Work from the failing connection to the agent task, model call, tool call, or callback.

Find the failing hop first. A card fetch, agent request, model call, and push delivery use different endpoints and can require different credentials.

## Gateway operations return 503 or UNAVAILABLE

Check Agents → Agent Settings → External Client URL. If it is empty, or its environment variable or vault reference resolves to an empty value, Bifrost disables Agent Gateway protocol operations. HTTP endpoints return 503 Service Unavailable and A2A gRPC operations return UNAVAILABLE. Registration and management can still succeed. Set Bifrost's public base URL to enable traffic; request headers do not provide a fallback.

HTTP responses use the standard Bifrost JSON error structure, with is_bifrost_error: true and error.message set to agent gateway disabled: configure a2a_external_client_url.

## The card will not fetch

Check the full card URL from Bifrost's network. A URL reachable from your laptop may not be reachable from a container or cluster node. The card must be an A2A card, not an HTML login page.

If it requires authentication, configure Card fetch options. Request authentication is used after discovery and cannot fix a protected card fetch. For a private certificate authority or mutual TLS, configure the card connection's TLS settings.

If the card fetch succeeds but calls fail, inspect the interfaces it advertises. Bifrost must reach those addresses too.

## The card returns 502 after a private destination is blocked

Bifrost fetches the upstream card when a client requests the gateway's card. If that connection is blocked by the Agent Gateway private network policy, the response is 502 Bad Gateway with an explanation in error.message:

```json theme={null}
{
  "is_bifrost_error": true,
  "status_code": 502,
  "error": {
    "message": "Agent card unavailable: the upstream destination is blocked by the Agent Gateway private network policy. Ask your Bifrost administrator to allow it in Agent Settings."
  },
  "extra_fields": {
    "routing_info": {}
  }
}
```

Ask an administrator to permit the destination in [Agent Settings → Private Network Allowlist](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md), client.a2a_private_allowlist in config.json, or bifrost.client.a2aPrivateAllowlist in Helm values. Link-local and cloud metadata addresses cannot be allowed. The consumer-facing response does not disclose the internal destination or credentials.

The management form's Fetch error includes the destination and configuration guidance. If a client displays only the HTTP status, inspect its response body for error.message.
