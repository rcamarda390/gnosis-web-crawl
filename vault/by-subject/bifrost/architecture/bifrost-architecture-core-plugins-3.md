---
title: "Plugins: **Request Processing Flow** (cont. 1)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: **Request Processing Flow** (cont. 1)."
relates_to: ["bifrost-architecture-core-plugins", "bifrost-architecture-core-plugins-2", "bifrost-architecture-core-plugins-4"]
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: **Request Processing Flow** (cont. 1).

## **Request Processing Flow** (cont. 1)

1. **PreRequestHooks** (per-request, registration order 1 → 2 → N): the **routing phase**. Plugins decide which provider/model the request goes to. Mutations to `req.Provider`/`req.Model`/`req.Fallbacks` commit to the shared request and are observed by every subsequent phase and every fallback attempt. There is no short-circuit. Plugin errors are non-blocking — logged as warnings and the pipeline continues to the next plugin. After all PreRequestHooks have run, the core validates `req.Provider`: an unresolved provider returns a 400 to the caller.
2. **PreLLMHooks** (per attempt, registration order 1 → 2 → N): pre-call transforms — caching, validation, content modification. May short-circuit with a synthetic response.
3. **Provider Call:** if no short-circuit occurred.
4. **PostLLMHooks** (per attempt, reverse order N → 2 → 1): response transforms — error recovery, logging, observability.

**Per-request vs per-attempt:** `PreRequestHook` runs **exactly once** at the top of `handleRequest` / `handleStreamRequest`, before any provider call. `PreLLMHook` and `PostLLMHook` run **once per provider attempt** — so if the primary call fails and a fallback fires, `PreLLMHook` and `PostLLMHook` run again on the fallback, but `PreRequestHook` does **not**. This is what makes `PreRequestHook` the right place for routing decisions: the decision is committed once and applies uniformly to the primary attempt and every fallback.

<Info>
  **When to use which hook:**

  * **PreRequestHook** → routing decisions (governance rules, load balancing, model-catalog provider resolution). Mutations to `req.Provider`/`req.Model`/`req.Fallbacks` stick.
  * **PreLLMHook** → per-attempt transforms (semantic-cache lookups, request validation, content rewrites). Mutations to provider/model are intentionally no-ops here.
  * **PostLLMHook** → per-attempt response handling (caching writes, logging, error recovery).
</Info>

#### **Short-Circuit Response Flow (Cache Hit)**

## **Request Processing Flow** (cont. 2)

```mermaid theme={null}
sequenceDiagram
    participant Client
    participant Bifrost
    participant Cache
    participant Auth
    participant Provider

    Client->>Bifrost: Request
    Note over Bifrost,Cache: PreRequestHook phase (routing decided)
    Bifrost->>Auth: PreLLMHook(request)
    Auth-->>Bifrost: modified request
    Bifrost->>Cache: PreLLMHook(request)
    Cache-->>Bifrost: LLMPluginShortCircuit{Response}
    Note over Provider: Provider call skipped
    Bifrost->>Cache: PostLLMHook(response)
    Cache-->>Bifrost: modified response
    Bifrost->>Auth: PostLLMHook(response)
    Auth-->>Bifrost: modified response
    Bifrost-->>Client: Cached Response
```

#### **Streaming Response Flow**

For streaming responses, the plugin pipeline executes post-hooks for every delta/chunk received from the provider:

```mermaid theme={null}
sequenceDiagram
    participant Client
    participant Bifrost
    participant Plugin1
    participant Plugin2
    participant Provider

    Client->>Bifrost: Stream Request
    Note over Bifrost,Plugin2: PreRequestHook phase (routing decided)
    Bifrost->>Plugin1: PreLLMHook(request)
    Plugin1-->>Bifrost: modified request
    Bifrost->>Plugin2: PreLLMHook(request)
    Plugin2-->>Bifrost: modified request
    Bifrost->>Provider: Stream API Call

    loop For Each Delta
        Provider-->>Bifrost: stream delta
        Bifrost->>Plugin2: PostLLMHook(delta)
        Plugin2-->>Bifrost: modified delta
        Bifrost->>Plugin1: PostLLMHook(delta)
        Plugin1-->>Bifrost: modified delta
        Bifrost-->>Client: Send Delta
    end

    Provider-->>Bifrost: final chunk (finish reason)
    Bifrost->>Plugin2: PostLLMHook(final)
    Plugin2-->>Bifrost: modified final
    Bifrost->>Plugin1: PostLLMHook(final)
    Plugin1-->>Bifrost: modified final
    Bifrost-->>Client: Final Chunk
```

**Streaming Execution Characteristics:**
