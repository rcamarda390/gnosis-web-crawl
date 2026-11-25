---
title: "gnosis-mcp as your self-hosted embeddings service"
category: docs
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/embeddings-service.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use gnosis-mcp as your self-hosted embeddings service."
relates_to:
  - by-subject/gnosis-mcp/docs/gnosis-mcp-docs-embeddings-service-2.md
---

# gnosis-mcp as your self-hosted embeddings service

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/docs/embeddings-service.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use gnosis-mcp as your self-hosted embeddings service.

> v0.14.0+

POST /v1/embed makes gnosis-mcp a drop-in OpenAI-shaped embeddings backend for any client that already knows how to talk to /v1/embeddings. Same Docker image you already use for docs search — just a different deployment profile.

## When this fits

- You have a backend or RAG pipeline that needs embeddings on a steady basis and the per-token API bill is starting to add up.
- You want your data to stay on your network.
- You want to pick the embedding model (and swap it later) without changing your backend code.
- You're already running gnosis-mcp anyway, so embeddings live next to your docs index for free.

## When it doesn't fit

- You need GPU-class throughput beyond what your server CPU can deliver. Self-hosting embeddings on CPU caps out around 30-100 embeds/sec per process for a 500M-param model.
- You need >100 embeddings/sec sustained from a single instance. (Run multiple instances behind a load balancer instead.)
- You need image / multimodal embeddings. This endpoint is text-only.

## Quick start

```bash
docker run -d \
  --name gnosis-embed \
  -p 8000:8000 \
  -e GNOSIS_MCP_TRANSPORT=streamable-http \
  -e GNOSIS_MCP_REST=true \
  -e GNOSIS_MCP_HOST=0.0.0.0 \
  -e GNOSIS_MCP_EMBED_PROVIDER=local \
  -e GNOSIS_MCP_EMBED_MODEL=intfloat/multilingual-e5-large \
  -e GNOSIS_MCP_EMBED_DIM=1024 \
  -e GNOSIS_MCP_EMBED_POOLING=mean \
  -e GNOSIS_MCP_API_KEY="$(openssl rand -hex 32)" \
  -v gnosis-data:/data \
  -v hf-cache:/root/.cache/huggingface \
  ghcr.io/nicholasglazer/gnosis-mcp:latest
```

Health check:

```bash
curl http://localhost:8000/health
```

Embed:

```bash
curl -X POST http://localhost:8000/v1/embed \
  -H "Authorization: Bearer $GNOSIS_MCP_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"texts": ["how do I get residency?", "¿cómo obtengo la residencia?"]}'
```

Response:

```json
{
  "model": "intfloat/multilingual-e5-large",
  "dim": 1024,
  "vectors": [[0.012, -0.087, ...], [0.014, -0.082, ...]],
  "usage": {"prompt_tokens": 14, "total_tokens": 14}
}
```

## Choosing a model

| Model | Params | Dim | Multilingual | Notes |
|---|---|---|---|---|
| MongoDB/mdbr-leaf-ir (default) | 23M | 384 | English-specialised | Fast on CPU; #1 MTEB ≤100M |
| intfloat/multilingual-e5-base | 278M | 768 | 100+ langs | Good balance for non-English |
| intfloat/multilingual-e5-large | 560M | 1024 | 100+ langs | Strong multilingual retrieval |
| BAAI/bge-m3 | 568M | 1024 | 100+ langs | Dense + sparse + multi-vector |
| intfloat/e5-large-v2 | 335M | 1024 | English | English-only large |

Switch by setting GNOSIS_MCP_EMBED_MODEL + GNOSIS_MCP_EMBED_DIM. First request after switch downloads the model from HuggingFace into /root/.cache/huggingface, so mount that volume to keep it across container restarts.

## OpenAI compatibility note

The endpoint URL and body shape are intentionally OpenAI-shaped (with texts as the field name instead of input to keep the array-only semantics explicit):

```python
import httpx

resp = httpx.post(
    "http://localhost:8000/v1/embed",
    headers={"Authorization": f"Bearer {api_key}"},
    json={"texts": ["hello"]},
).json()
vector = resp["vectors"][0]
```

If you're migrating from openai.embeddings.create(model="text-embedding-3-small", input="hello"), swap the URL and rename the field from input to texts. The response shape (model, dim, vectors, usage.prompt_tokens) matches what most consumers expect.

## Limits

- 256 texts per request (returns 400 if exceeded).
- 50 KB per individual text (returns 400 if exceeded).
- Bearer auth via GNOSIS_MCP_API_KEY — required for any non-trusted-network deployment.
- Per-request model override is honored, but stays inside the configured embed_provider. Cross-provider routing (e.g. switch from local ONNX to OpenAI API mid-request) is not supported.
