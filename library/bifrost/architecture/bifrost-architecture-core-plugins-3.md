---
title: "Plugins: Request Processing Flow (cont. 2)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Request Processing Flow (cont. 2)."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins-2.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins-4.md
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Request Processing Flow (cont. 2).

## Request Processing Flow (cont. 2)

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

#### Streaming Response Flow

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

Streaming Execution Characteristics:

## Request Processing Flow (cont. 3)

1. Delta Processing:
   * Each stream delta (chunk) goes through all post-hooks
   * Plugins can modify/transform each delta before it reaches the client
   * Deltas can contain: text content, tool calls, role changes, or usage info

2. Special Delta Types:
   * Start Event: Initial delta with role information
   * Content Delta: Regular text or tool call content
   * Usage Update: Token usage statistics (if enabled)
   * Final Chunk: Contains finish reason and any final metadata

3. Plugin Considerations:
   * Plugins must handle streaming responses efficiently
   * Each delta should be processed quickly to maintain stream responsiveness
   * Plugins can track state across deltas using context
   * Heavy processing should be done asynchronously

4. Error Handling:
   * If a post-hook returns an error, it's sent as an error stream chunk
   * Stream is terminated after error chunks
   * Plugins can recover from errors by providing valid responses

5. Performance Optimization:
   * Lightweight delta processing to minimize latency
   * Object pooling for common data structures
   * Non-blocking operations for logging and metrics
   * Efficient memory management for stream processing

> Streaming Details: [Streaming Guide →](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-streaming.md)

Short-Circuit Rules:

* Provider Skipped: When plugin returns short-circuit response/error
* PostLLMHook Guarantee: All executed PreHooks get corresponding PostLLMHook calls
* Reverse Order: PostHooks execute in reverse order of PreHooks

#### Short-Circuit Error Flow (Allow Fallbacks)
