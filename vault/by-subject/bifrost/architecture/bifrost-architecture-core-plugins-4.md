---
title: "Plugins: **Request Processing Flow** (cont. 3)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: **Request Processing Flow** (cont. 3)."
relates_to: ["bifrost-architecture-core-plugins", "bifrost-architecture-core-plugins-3", "bifrost-architecture-core-plugins-5"]
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: **Request Processing Flow** (cont. 3).

## **Request Processing Flow** (cont. 3)

1. **Delta Processing:**
   * Each stream delta (chunk) goes through all post-hooks
   * Plugins can modify/transform each delta before it reaches the client
   * Deltas can contain: text content, tool calls, role changes, or usage info

2. **Special Delta Types:**
   * **Start Event:** Initial delta with role information
   * **Content Delta:** Regular text or tool call content
   * **Usage Update:** Token usage statistics (if enabled)
   * **Final Chunk:** Contains finish reason and any final metadata

3. **Plugin Considerations:**
   * Plugins must handle streaming responses efficiently
   * Each delta should be processed quickly to maintain stream responsiveness
   * Plugins can track state across deltas using context
   * Heavy processing should be done asynchronously

4. **Error Handling:**
   * If a post-hook returns an error, it's sent as an error stream chunk
   * Stream is terminated after error chunks
   * Plugins can recover from errors by providing valid responses

5. **Performance Optimization:**
   * Lightweight delta processing to minimize latency
   * Object pooling for common data structures
   * Non-blocking operations for logging and metrics
   * Efficient memory management for stream processing

> **Streaming Details:** [Streaming Guide →](../../quickstart/gateway/streaming)

**Short-Circuit Rules:**

* **Provider Skipped:** When plugin returns short-circuit response/error
* **PostLLMHook Guarantee:** All executed PreHooks get corresponding PostLLMHook calls
* **Reverse Order:** PostHooks execute in reverse order of PreHooks

#### **Short-Circuit Error Flow (Allow Fallbacks)**

## **Request Processing Flow** (cont. 4)

```mermaid theme={null}
sequenceDiagram
    participant Client
    participant Bifrost
    participant Plugin1
    participant Provider1
    participant Provider2

    Client->>Bifrost: Request (Provider1 + Fallback Provider2)
    Bifrost->>Plugin1: PreLLMHook(request)
    Plugin1-->>Bifrost: LLMPluginShortCircuit{Error, AllowFallbacks=true}
    Note over Provider1: Provider1 call skipped
    Bifrost->>Plugin1: PostLLMHook(error)
    Plugin1-->>Bifrost: error unchanged

    Note over Bifrost: Try fallback provider
    Bifrost->>Plugin1: PreLLMHook(request for Provider2)
    Plugin1-->>Bifrost: modified request
    Bifrost->>Provider2: API Call
    Provider2-->>Bifrost: response
    Bifrost->>Plugin1: PostLLMHook(response)
    Plugin1-->>Bifrost: modified response
    Bifrost-->>Client: Final Response
```

#### **Error Recovery Flow**

```mermaid theme={null}
sequenceDiagram
    participant Client
    participant Bifrost
    participant Plugin1
    participant Plugin2
    participant Provider
    participant RecoveryPlugin

    Client->>Bifrost: Request
    Bifrost->>Plugin1: PreLLMHook(request)
    Plugin1-->>Bifrost: modified request
    Bifrost->>Plugin2: PreLLMHook(request)
    Plugin2-->>Bifrost: modified request
    Bifrost->>RecoveryPlugin: PreLLMHook(request)
    RecoveryPlugin-->>Bifrost: modified request
    Bifrost->>Provider: API Call
    Provider-->>Bifrost: error
    Bifrost->>RecoveryPlugin: PostLLMHook(error)
    RecoveryPlugin-->>Bifrost: recovered response
    Bifrost->>Plugin2: PostLLMHook(response)
    Plugin2-->>Bifrost: modified response
    Bifrost->>Plugin1: PostLLMHook(response)
    Plugin1-->>Bifrost: modified response
    Bifrost-->>Client: Recovered Response
```

**Error Recovery Features:**

* **Error Transformation:** Plugins can convert errors to successful responses
* **Graceful Degradation:** Provide fallback responses for service failures
* **Context Preservation:** Error context is maintained through recovery process
