---
title: "Pipeline Extensions: Per-request upstream routing with x-headroom-base-url"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/pipeline-extensions.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Pipeline Extensions: Per-request upstream routing with x-headroom-base-url."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-pipeline-extensions.md
---

# Pipeline Extensions

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/pipeline-extensions.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Pipeline Extensions: Per-request upstream routing with x-headroom-base-url.

## Per-request upstream routing with x-headroom-base-url

To route different models through one Headroom instance to different OpenAI-compatible upstream bases — instead of one global OPENAI_API_URL / OPENAI_TARGET_API_URL per proxy process — send the x-headroom-base-url request header. The dedicated OpenAI handlers (/v1/chat/completions, /v1/responses) and the generic passthrough route all honor it, falling back to the configured upstream when absent:

```bash
curl http://localhost:8787/v1/chat/completions \
  -H "content-type: application/json" \
  -H "x-headroom-base-url: https://api.example-gateway.ai/gemini-3-flash" \
  -d '{"model": "gemini-3-flash", "messages": [{"role": "user", "content": "hi"}]}'
```

Internal x-headroom-* headers (including this one) are stripped before the request is forwarded upstream by default — see HEADROOM_STRIP_INTERNAL_HEADERS in [Configuration](https://github.com/docs/configuration).

Because this header is client-driven, operator-configured secret headers (OPENAI_TARGET_API_HEADERS / ANTHROPIC_TARGET_API_HEADERS) are only attached when the resolved upstream origin (scheme, host and port) is one you designated — a configured provider target, or an entry in HEADROOM_UPSTREAM_ALLOWED_HOSTS. Other upstreams are still routed to, just without those headers. See [Configuration](https://github.com/docs/configuration) for details.

## Per-request model routing with request.state.headroom_route

x-headroom-base-url is client-driven and points at one OpenAI-compatible base. When the choice of model belongs to an extension instead of the caller — a router that picks a cheaper model per turn, say — publish it on the request state and Headroom serves that one request from a backend that speaks the target provider:

```python
# middleware or an extension holding the request
request.state.headroom_route = SimpleNamespace(
    model="moonshot/kimi-k2",   # required
    provider="moonshot",        # optional; inferred from the model id if absent
    reason="cheaper at this prefix length",
)
```

The contract, in headroom/proxy/route_advice.py:

- Absent means unchanged. No advice — or advice that is malformed, names an unknown provider, or fails to build a backend — and the request takes exactly the path it took before. A routing preference can never take traffic down.
- Duck-typed, so an extension does not import Headroom to publish one.
- A native provider (anthropic) needs no backend switch — rewrite body["model"] yourself. A foreign one is translated by a LiteLLMBackend built for it, and Headroom writes the model id.
- Backends are built once per provider and cached; a provider that fails to build is not retried per request.
- Honored on /v1/messages and /v1/chat/completions, streaming and non-streaming alike. (Not the Responses API, which does not use the backend abstraction.)

routemegood is the reference consumer of this seam: it decides, Headroom routes.
