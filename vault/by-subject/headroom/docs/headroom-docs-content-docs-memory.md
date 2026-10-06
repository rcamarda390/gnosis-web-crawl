---
title: "Persistent Memory"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Persistent Memory."
relates_to: ["headroom-docs-content-docs-memory-2"]
---

# Persistent Memory

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Persistent Memory.

LLMs have two fundamental limitations: context windows overflow with too much history, and every conversation starts from zero. Persistent Memory solves both by extracting key facts, persisting them, and injecting them when relevant.

This is **temporal compression** -- instead of carrying 10,000 tokens of conversation history, carry 100 tokens of extracted memories.

## Quick Start

```python
from openai import OpenAI
from headroom import with_memory

# One line -- that's it
client = with_memory(OpenAI(), user_id="alice")

# Use exactly like normal
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "I prefer Python for backend work"}]
)
# Memory extracted INLINE -- zero extra latency

# Later, in a new conversation...
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "What language should I use?"}]
)
# Response uses the Python preference from memory
```

## How It Works

The `with_memory()` wrapper intercepts every chat completion call:

1. **Inject** -- Semantic search finds relevant memories and prepends them to the user message
2. **Instruct** -- Adds a memory extraction instruction to the system prompt
3. **Call** -- Forwards the request to the LLM
4. **Parse** -- Extracts the `<memory>` block from the response
5. **Store** -- Saves with embeddings, vector index, and full-text search index
6. **Return** -- Cleans the response (strips the memory block before returning)

Memory extraction happens **inline** as part of the LLM response. No extra API calls, no extra latency.

## Hierarchical Scoping

Memories exist at four scope levels, from broadest to narrowest:

| Scope | Persists Across | Use Case |
|-------|-----------------|----------|
| **User** | All sessions, all time | Long-term preferences, identity |
| **Session** | Current session only | Current task context |
| **Agent** | Current agent in session | Agent-specific context |
| **Turn** | Single turn only | Ephemeral working memory |

```python
from openai import OpenAI
from headroom import with_memory

# Session 1: Morning
client1 = with_memory(
    OpenAI(),
    user_id="bob",
    session_id="morning-session",
)
response = client1.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "I prefer Go for performance-critical code"}]
)
# Memory stored at USER level (persists across sessions)

# Session 2: Afternoon (different session, same user)
client2 = with_memory(
    OpenAI(),
    user_id="bob",
    session_id="afternoon-session",
)
response = client2.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "What language for my new microservice?"}]
)
# Recalls Go preference from morning session
```

## Memory Categories

There is no dedicated `category` field on `Memory` or parameter on `add()`
(`headroom/memory/models.py`, `headroom/memory/core.py`) -- store a
free-form category string in the `metadata` dict instead, e.g.
`metadata={"category": "fact"}`. These are the conventional category values
used in Headroom's own examples for organization and retrieval:

| Category | Description | Examples |
|----------|-------------|----------|
| `"preference"` | Likes, dislikes, preferred approaches | "Prefers Python", "Likes dark mode" |
| `"fact"` | Identity, role, constraints | "Works at fintech startup", "Senior engineer" |
| `"context"` | Current goals, ongoing tasks | "Migrating to microservices", "Working on auth" |
| `"entity"` | Information about entities | "Project Apollo uses React", "Team lead is Sarah" |
| `"decision"` | Decisions made | "Chose PostgreSQL over MySQL" |
| `"insight"` | Derived insights | "User tends to prefer typed languages" |
