---
title: "LiteLLM"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/litellm.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use LiteLLM."
relates_to: ["headroom-docs-content-docs-litellm-2"]
---

# LiteLLM

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/litellm.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use LiteLLM.

Headroom integrates with [LiteLLM](https://github.com/BerriAI/litellm) as a callback that compresses messages before they reach any provider. One line to enable, works with all 100+ LiteLLM-supported providers.

<Callout type="info">
Looking for the proxy's `--backend vertex_ai` / `bedrock` options
instead? Those make the Headroom **proxy** call cloud providers through LiteLLM — a
different mechanism from the callback documented here. See
[Cloud providers](/docs/proxy#cloud-providers).
</Callout>

## Installation

```bash
pip install headroom-ai litellm
```

## Quick start

```python
import litellm
from headroom.integrations.litellm_callback import HeadroomCallback

litellm.callbacks = [HeadroomCallback()]

# All calls now compressed automatically
response = litellm.completion(model="gpt-4o", messages=[...])
response = litellm.completion(model="bedrock/claude-sonnet", messages=[...])
response = litellm.completion(model="azure/gpt-4o", messages=[...])
```

The callback compresses messages in LiteLLM's `async_pre_call_hook` before they reach the provider.

## How it works

1. You call `litellm.completion()` with your messages
2. `HeadroomCallback.async_pre_call_hook` compresses the messages
3. LiteLLM sends the compressed messages to the provider
4. The response comes back unchanged

This works with every provider LiteLLM supports: OpenAI, Anthropic, Bedrock, Azure, Vertex AI, Cohere, Groq, Mistral, Together, Ollama, and more.

<Callout type="warning" title="Claude Code auto mode">
LiteLLM and other schema-translating routes are not claimed to preserve Claude
Code's server-side auto-mode classifier protocol. Requests continue to fail
open as ordinary model traffic, but Claude Code may use its billable
client-side classifier fallback. Native Anthropic transport is the supported
path until an adapter has an end-to-end safeguard fixture.
</Callout>

## With LiteLLM Proxy

If you run LiteLLM as a proxy server, use the ASGI middleware:

```python
from litellm.proxy.proxy_server import app
from headroom.integrations.asgi import CompressionMiddleware

app.add_middleware(CompressionMiddleware)
```

Or configure via YAML:

```yaml
# litellm_config.yaml
litellm_settings:
  callbacks: ["headroom.integrations.litellm_callback.HeadroomCallback"]
```

## Direct compress() with LiteLLM

You can also use `compress()` directly instead of the callback:

```python
import litellm
from headroom import compress

messages = [{"role": "user", "content": large_content}]
compressed = compress(messages, model="bedrock/claude-sonnet")

response = litellm.completion(
    model="bedrock/claude-sonnet",
    messages=compressed.messages,
)

print(f"Saved {compressed.tokens_saved} tokens")
```

## ASGI middleware

Drop-in middleware for any ASGI application. Intercepts `/v1/messages`, `/v1/chat/completions`, `/v1/responses`, and `/chat/completions`:

```python
from fastapi import FastAPI
from headroom.integrations.asgi import CompressionMiddleware

app = FastAPI()
app.add_middleware(CompressionMiddleware)
```

Response headers include `x-headroom-compressed: true` and `x-headroom-tokens-saved: 1234`.
