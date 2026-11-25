---
title: "Kong AI Gateway"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/kong-ai-gateway.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Kong AI Gateway."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-kong-ai-gateway-2.md
---

# Kong AI Gateway

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/kong-ai-gateway.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Kong AI Gateway.

Headroom integrates with [Kong AI Gateway](https://developer.konghq.com/ai-gateway/) as its compression service. Kong sends each request to Headroom, Headroom compresses it, and Kong forwards the compressed request to the LLM provider. Applications that call the gateway get compressed requests without installing Headroom themselves.

Kong AI Gateway routes requests from applications to LLM providers. You configure it in Kong Konnect, and data plane nodes that you run handle the traffic. Headroom connects to it through Kong's [AI Prompt Compressor](https://developer.konghq.com/ai-gateway/policies/ai-prompt-compressor/#headroom-compressor-service) policy.

## How it works

```
Your app ──▶ Kong AI Gateway ──▶ LLM provider
                  │    ▲
                  ▼    │
                Headroom
```

1. Your app sends a chat request to a model on Kong AI Gateway.
2. Kong sends the request to Headroom. Headroom compresses the large parts, such as tool results, logs, and JSON, and sends the request back.
3. Kong forwards the compressed request to the LLM provider and returns the response to your app.

Kong also sends a session ID with each request, built from a header such as x-session-id when the request carries one. Headroom uses it to return the earlier turns of a conversation unchanged, so the provider's prompt cache keeps matching them. See [Session mode](https://github.com/docs/proxy#session-mode).

## Installation

Install Headroom 0.37.0 or later with the proxy extra, on a host the Kong data plane can reach:

```bash
pip install "headroom-ai[proxy]"
```

Start the proxy so the data plane can call it:

```bash
export HEADROOM_PROXY_TOKEN="$(openssl rand -hex 32)"
HEADROOM_COMPRESS_ALLOW_REMOTE=1 headroom proxy --host 0.0.0.0 --port 8787
```

By default, Headroom accepts compression requests only from the machine it runs on. HEADROOM_COMPRESS_ALLOW_REMOTE=1 accepts them from the data plane, and HEADROOM_PROXY_TOKEN is the token Kong sends with each one. Keep the token for the next step. To run Headroom in a container instead, see the manual docker run instructions in [Docker install](https://github.com/docs/docker-install), pass both variables to the container, and publish its port on an interface the data plane can reach. The Docker-native wrapper publishes on loopback only; setting these variables does not change that binding.

Use one Headroom process

Point Kong at a single Headroom process, such as one next to each data plane node or one that all nodes share. A conversation's session lives in the process that served it, so don't put several instances behind a load balancer.
