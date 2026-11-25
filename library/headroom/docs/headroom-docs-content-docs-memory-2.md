---
title: "Persistent Memory: Memory Categories"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Memory: Memory Categories."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-memory.md
  - by-subject/headroom/docs/headroom-docs-content-docs-memory-3.md
---

# Persistent Memory

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Memory: Memory Categories.

## Memory Categories

There is no dedicated category field on Memory or parameter on add()
(headroom/memory/models.py, headroom/memory/core.py) -- store a
free-form category string in the metadata dict instead, e.g.
metadata={"category": "fact"}. These are the conventional category values
used in Headroom's own examples for organization and retrieval:

| Category | Description | Examples |
|----------|-------------|----------|
| "preference" | Likes, dislikes, preferred approaches | "Prefers Python", "Likes dark mode" |
| "fact" | Identity, role, constraints | "Works at fintech startup", "Senior engineer" |
| "context" | Current goals, ongoing tasks | "Migrating to microservices", "Working on auth" |
| "entity" | Information about entities | "Project Apollo uses React", "Team lead is Sarah" |
| "decision" | Decisions made | "Chose PostgreSQL over MySQL" |
| "insight" | Derived insights | "User tends to prefer typed languages" |

## Memory API

The with_memory() wrapper exposes a .memory attribute for direct access:

```python
client = with_memory(OpenAI(), user_id="alice")

# Search memories (semantic)
results = client.memory.search("python preferences", top_k=5)
for memory in results:
    print(f"{memory.content}")

# Add a memory manually
client.memory.add(
    "User is a senior engineer",
    importance=0.9,
)

# Get all memories for this user
all_memories = client.memory.get_all()

# Clear all memories
client.memory.clear()

# Get stats
# `stats()` currently returns only {"total": N} -- there is no
# per-category breakdown (`headroom/memory/wrapper.py:342-348`).
stats = client.memory.stats()
print(f"Total memories: {stats['total']}")
```

## Temporal Versioning

When facts change, Headroom creates a supersession chain that preserves history:

```python
from headroom.memory import HierarchicalMemory, MemoryFilter

memory = await HierarchicalMemory.create()

# Original fact
# `category` is a convention, not a keyword argument -- `add()` has no
# `category` param (`headroom/memory/core.py`); store it in `metadata`.
orig = await memory.add(
    content="User works at Google",
    user_id="alice",
    metadata={"category": "fact"},
)

# User changes jobs -- supersede the old memory
new = await memory.supersede(
    old_memory_id=orig.id,
    new_content="User now works at Anthropic",
)

# Query current state (excludes superseded by default)
current = await memory.query(MemoryFilter(
    user_id="alice",
    include_superseded=False,
))
# Returns only "User now works at Anthropic"

# Get the full chain
chain = await memory.get_history(new.id)
# [
#   Memory(content="User works at Google", is_current=False),
#   Memory(content="User now works at Anthropic", is_current=True),
# ]
```

This gives you an audit trail, the ability to debug why the LLM made certain decisions, and rollback if needed.

## Embedder Backends

```python
from headroom.memory import MemoryConfig, EmbedderBackend

# ONNX embeddings (recommended -- fast, free, private; ~30 MB int8-quantized)
# Note: EmbedderBackend.LOCAL requires PyTorch (~2 GB); use ONNX instead.
config = MemoryConfig(
    embedder_backend=EmbedderBackend.ONNX,
    embedder_model="BAAI/bge-small-en-v1.5",
)

# OpenAI embeddings (higher quality, costs money)
config = MemoryConfig(
    embedder_backend=EmbedderBackend.OPENAI,
    openai_api_key="sk-...",
    embedder_model="text-embedding-3-small",
)

# Ollama embeddings (local server, many models)
config = MemoryConfig(
    embedder_backend=EmbedderBackend.OLLAMA,
    ollama_base_url="http://localhost:11434",
    embedder_model="nomic-embed-text",
)
```
