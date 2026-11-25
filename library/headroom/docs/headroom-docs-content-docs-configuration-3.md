---
title: "Configuration: Proxy upstream override (x-headroom-base-url) (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Configuration: Proxy upstream override (x-headroom-base-url) (cont. 1)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-2.md
  - by-subject/headroom/docs/headroom-docs-content-docs-configuration-4.md
---

# Configuration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/configuration.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Configuration: Proxy upstream override (x-headroom-base-url) (cont. 1).

## Proxy upstream override (x-headroom-base-url) (cont. 1)

- the origin (scheme, host and port) of that provider's own target: for
  OPENAI_TARGET_API_HEADERS, OPENAI_TARGET_API_URL or https://api.openai.com;
  for ANTHROPIC_TARGET_API_HEADERS, ANTHROPIC_TARGET_API_URL, the oMLX target
  or https://api.anthropic.com (the OpenAI headers never go to Anthropic's API,
  and the reverse), or
- an entry in HEADROOM_UPSTREAM_ALLOWED_HOSTS (comma-separated). A bare host
  means https on port 443; write host:port for https on another port, or a
  full URL such as http://gateway.internal:4000 for plain http.

A request to any other upstream is still proxied — it just does not carry
your configured headers, and the proxy logs
upstream_extra_headers_withheld host=<scheme>://<host>:<port> once per origin. If you route to a
gateway via this header and need your configured headers to reach it, add its
host to HEADROOM_UPSTREAM_ALLOWED_HOSTS:

```bash
export HEADROOM_UPSTREAM_ALLOWED_HOSTS="api.example-gateway.ai,http://gateway.internal:4000"
```

Matching is on the parsed origin and is exact — no wildcards — so
api.anthropic.com.evil.example and https://api.anthropic.com@evil.example
do not match api.anthropic.com, and neither do http://api.anthropic.com or
https://api.anthropic.com:8443. If you listed a bare host and reach that
gateway over plain http or on a non-default port, list it with that scheme and
port instead (for example http://gateway.internal:4000), or your configured
headers are no longer sent to it.

#### x-headroom-base-url is refused when an outbound proxy is in the way

Because the destination is chosen by the client, the proxy validates it by
resolving the hostname and rejecting non-public addresses — and then dials the
address it validated, rather than resolving the name a second time at connect
time. Without that second half, a hostname whose authoritative DNS is
attacker-controlled can answer the check with a public address and the
connection with 169.254.169.254 or an RFC1918 host (DNS rebinding).

## Proxy upstream override (x-headroom-base-url) (cont. 2)

An outbound HTTP or SOCKS proxy (HTTP_PROXY, HTTPS_PROXY, ALL_PROXY) is
handed the target *by name* — in the request line, in CONNECT, in the SOCKS5
address — and resolves it itself, from its own network, after the check ran.
Headroom cannot enforce the validated address there, so a request carrying
x-headroom-base-url that would route through the proxy is refused rather
than forwarded on a verdict nothing enforces.

This affects only client-supplied upstreams. Every operator-configured provider
URL goes through the proxy exactly as before. If you need a specific endpoint
reachable via x-headroom-base-url through an outbound proxy, name it in
HEADROOM_ALLOWED_BASE_URLS — an explicit operator decision to admit that
destination by name, which also turns off the resolve-and-pin check for it.

## SmartCrusher Configuration

Fine-tune JSON compression behavior:

```python
from headroom.transforms import SmartCrusherConfig

config = SmartCrusherConfig(
    # Maximum items to keep after compression
    max_items_after_crush=15,

    # Minimum tokens before applying compression
    min_tokens_to_crush=200,

    # Fraction of items always kept from the start/end
    first_fraction=0.3,
    last_fraction=0.15,

    # Variance threshold for statistical analysis
    variance_threshold=2.0,
)
```

## CacheAligner Configuration

Control prefix stabilization for provider cache hit rates:

```python
from headroom import CacheAlignerConfig

config = CacheAlignerConfig(
    # Enable/disable cache alignment
    enabled=True,

    # Use custom regex patterns instead of the built-in dynamic-content
    # detector (use_dynamic_detector=False activates date_patterns)
    use_dynamic_detector=False,
    date_patterns=[
        r"Today is \w+ \d+, \d{4}",
        r"Current time: .*",
    ],
)
```
