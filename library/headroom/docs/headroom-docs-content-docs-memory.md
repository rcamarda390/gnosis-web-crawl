---
title: "Persistent Memory"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Persistent Memory."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-memory-2.md
---

# Persistent Memory

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/memory.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Persistent Memory.

LLMs have two fundamental limitations: context windows overflow with too much history, and every conversation starts from zero. Persistent Memory solves both by extracting key facts, persisting them, and injecting them when relevant.

This is temporal compression -- instead of carrying 10,000 tokens of conversation history, carry 100 tokens of extracted memories.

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

The with_memory() wrapper intercepts every chat completion call:

1. Inject -- Semantic search finds relevant memories and prepends them to the user message
2. Instruct -- Adds a memory extraction instruction to the system prompt
3. Call -- Forwards the request to the LLM
4. Parse -- Extracts the <memory> block from the response
5. Store -- Saves with embeddings, vector index, and full-text search index
6. Return -- Cleans the response (strips the memory block before returning)

Memory extraction happens inline as part of the LLM response. No extra API calls, no extra latency.

## Proxy Project Scope

With proxy memory enabled, local project mode gives each resolved workspace
its own SQLite database at
<memory-db-parent>/memories/projects/<project-key>/memory.db.
Use --memory-db-path to choose the base database path.

Resolution checks x-headroom-project-id, then x-headroom-cwd, then
--memory-project-root, then the client's system-prompt working directory.
Claude Code / Codex cwd lines and pi's <cwd>...</cwd> block are supported.
The same directory produces the same project key across these formats;
explicit request headers still win. A pi cwd block in ordinary user content
does not select a project.

With the default empty fallback, Anthropic requests with an unresolved project
receive neither memory context nor Headroom memory tools, even when the session
previously injected those tools. Client-owned tools are left alone. Once scope
is restored, the session can replay its memory definitions. Explicit user /
global storage and configured global fallback keep their existing behavior.

## Hierarchical Scoping

Memories exist at four scope levels, from broadest to narrowest:

| Scope | Persists Across | Use Case |
|-------|-----------------|----------|
| User | All sessions, all time | Long-term preferences, identity |
| Session | Current session only | Current task context |
| Agent | Current agent in session | Agent-specific context |
| Turn | Single turn only | Ephemeral working memory |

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
