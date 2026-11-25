---
title: "Persistent Memory: Embedding Runtime / GPU Offload (Apple Silicon)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Memory: Embedding Runtime / GPU Offload (Apple Silicon)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-memory.md
  - by-subject/headroom/docs/headroom-docs-content-docs-memory-2.md
---

# Persistent Memory

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Memory: Embedding Runtime / GPU Offload (Apple Silicon).

## Embedding Runtime / GPU Offload (Apple Silicon)

By default the proxy's memory embedder runs on the ONNX CPU backend -- fast
and dependency-light, but CPU-only. Under sustained load the embedding step can
saturate the CPU and make the proxy less responsive.

On Apple Silicon you can opt in to running the embedder on the Apple GPU
(MPS) instead, which offloads that work off the CPU and keeps the proxy
responsive. Install the extra and set the env var:

```bash
pip install "headroom-ai[pytorch-mps]"   # also works as [pytorch_mps]
export HEADROOM_EMBEDDER_RUNTIME=pytorch_mps
```

When set, the embedder runs via the torch sentence-transformers backend on the
Apple GPU instead of the default ONNX CPU embedder. Notes:

- Strictly opt-in. pytorch_mps is the only accepted value; anything else
  (or unset) keeps the default ONNX CPU embedder. Default behavior is unchanged,
  and there is no CLI flag -- it is env-var only.
- Auto-fallback. It only activates when Apple MPS is actually available
  (Apple Silicon + torch). If MPS is unavailable or torch/sentence-transformers
  is not installed, it logs a warning and uses the existing default embedder
  selection path: ONNX when available, then the pre-existing local
  sentence-transformers fallback.
- MPS serialization. torch-MPS is not thread-safe, so the embedder
  serializes MPS encode calls internally via a single-worker executor. This is
  automatic -- there is nothing to configure.

## Storage

Storage uses SQLite for CRUD and filtering, HNSW for vector similarity search, and FTS5 for full-text keyword search. All embedded -- no external services required.

```python
config = MemoryConfig(
    db_path="memory.db",
    vector_dimension=384,
    hnsw_ef_construction=200,
    hnsw_m=16,
    hnsw_ef_search=50,
    cache_enabled=True,
    cache_max_size=1000,
)
```

## Direct Mem0 / Qdrant payload (mem0 2.x)

The qdrant-neo4j backend (DirectMem0Adapter) writes facts straight into Qdrant so Mem0 can skip its extra LLM extraction. mem0ai 2.x search (Memory.search → _search_vector_store) skips any point whose payload has no data field. New writes store the fact under both:

- data — required for mem0 2.x search
- memory — legacy alias for older payload readers

Existing collections written before this contract only have memory. Those points still sit in Qdrant, but search_memories returns nothing for them until you copy memory onto data:

```python
from qdrant_client import QdrantClient

client = QdrantClient(...)  # same URL/host as Headroom
collection = "headroom_memories"  # Mem0Config.collection_name
offset = None
while True:
    points, offset = client.scroll(
        collection_name=collection,
        with_payload=True,
        limit=100,
        offset=offset,
    )
    updates = []
    for point in points:
        payload = point.payload or {}
        if payload.get("data") or not payload.get("memory"):
            continue
        updates.append(point.id)
        client.set_payload(
            collection_name=collection,
            payload={"data": payload["memory"]},
            points=[point.id],
        )
    if offset is None:
        break
```

Run this once per collection after upgrading. New saves already write data and do not need a second pass.

## Provider Compatibility

Memory works with any OpenAI-compatible client:

```python
from openai import OpenAI
from headroom import with_memory

# OpenAI
client = with_memory(OpenAI(), user_id="alice")

# Azure OpenAI
client = with_memory(
    OpenAI(base_url="https://your-resource.openai.azure.com/..."),
    user_id="alice",
)

# Groq
from groq import Groq
client = with_memory(Groq(), user_id="alice")
```

## Performance

| Operation | Latency | Notes |
|-----------|---------|-------|
| Memory injection | &lt;50ms | Local embeddings + HNSW search |
| Memory extraction | +50-100 tokens | Part of LLM response (inline) |
| Memory storage | &lt;10ms | SQLite + HNSW + FTS5 indexing |
| Cache hit | &lt;1ms | LRU cache lookup |
