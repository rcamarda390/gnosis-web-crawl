---
title: "Kong AI Gateway: Quick start"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/kong-ai-gateway.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Kong AI Gateway: Quick start."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-kong-ai-gateway.md
---

# Kong AI Gateway

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/kong-ai-gateway.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Kong AI Gateway: Quick start.

## Quick start

You need an AI Gateway (version 2.2 or later) with at least one AI Model, and kongctl, Kong's command-line tool for Konnect. If you don't have them yet, follow Kong's [AI Gateway getting started guide](https://developer.konghq.com/ai-gateway/get-started/). It creates a gateway with a local data plane, exports the gateway's ID as AI_GATEWAY_ID, and adds a model. To use a gateway you already have, run kongctl get ai-gateways -o yaml and export the id of your gateway as AI_GATEWAY_ID. On Kubernetes, Kong's [Kong Operator guide](https://developer.konghq.com/operator/konnect/how-to/ai-gateway-headroom/) deploys Headroom and the policy together instead.

The policy below tells Kong where Headroom runs. Save it as headroom-policy.yaml:

```yaml
ai_gateway_policies:
  - ref: headroom-compressor
    ai_gateway: !lookup {id: !env AI_GATEWAY_ID}
    name: headroom-compressor
    display_name: Headroom compressor
    type: ai-prompt-compressor
    enabled: true
    global: true
    config:
      provider: headroom
      compressor_url: http://host.docker.internal:8787/v1/compress
      timeout: 45000
      stop_on_error: true
      headroom:
        proxy_token: !env HEADROOM_PROXY_TOKEN
```

compressor_url is the address of Headroom's [/v1/compress](https://github.com/docs/proxy#post-v1compress) endpoint as the data plane sees it. host.docker.internal works when the data plane runs in Docker Desktop on the same machine as Headroom, for example the local data plane from Kong's getting started guide. For a data plane on a separate host, use an HTTPS endpoint with a trusted certificate, such as https://headroom.example.com/v1/compress, through a TLS reverse proxy in front of Headroom. The connection carries both the proxy token and prompt content. Restrict access to the Headroom listener to the data plane or TLS reverse proxy; do not expose the HTTP listener directly on a public network.

## Quick start (cont. 1)

kongctl reads AI_GATEWAY_ID and HEADROOM_PROXY_TOKEN from the environment when it applies the file. In the terminal where you run kongctl, set the token to the value Headroom runs with, then apply the file:

```bash
export HEADROOM_PROXY_TOKEN='<the token Headroom runs with>'
kongctl apply -f headroom-policy.yaml
```

kongctl shows the change it's about to make and asks you to type yes to confirm.

With global: true, the policy applies to every AI Model on the gateway. To see it work, send a request that carries a large tool result or log output, since short prompts aren't compressed. Headroom logs a line like this for each request it compresses:

```
Pipeline complete: 10275 -> 5148 tokens (saved 5127, 49.9% reduction)
```

curl http://localhost:8787/stats on the Headroom host shows the totals.

## Options

These fields go under config in the policy. See Kong's [policy reference](https://developer.konghq.com/ai-gateway/policies/ai-prompt-compressor/#configure-headroom-connection) for the rest of the configuration.

| Field | Description |
| --- | --- |
| compressor_url | The address of Headroom's /v1/compress endpoint as the data plane sees it. Include the path: Kong uses the URL exactly as written. |
| headroom.proxy_token | The token Headroom runs with (HEADROOM_PROXY_TOKEN). Kong requires it whenever compressor_url isn't a loopback address. |
| headroom.session_id_headers | The request headers Kong builds the session ID from. The default list includes x-session-id. |
| stop_on_error | true (default) returns an error to your app when the call to Headroom fails. false sends the original, uncompressed request to the provider instead. |
| timeout | How long Kong waits for Headroom, in milliseconds. The default is 10000. |

global sits next to config. To compress only some models, set global: false and add headroom-compressor to the policies list of each AI Model that should use it.
