---
title: "Plugins: Request Processing Flow (cont. 4)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Request Processing Flow (cont. 4)."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins-3.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins-5.md
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Request Processing Flow (cont. 4).

## Request Processing Flow (cont. 4)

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

#### Error Recovery Flow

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

Error Recovery Features:

* Error Transformation: Plugins can convert errors to successful responses
* Graceful Degradation: Provide fallback responses for service failures
* Context Preservation: Error context is maintained through recovery process

## Complex Plugin Decision Flow

Real-world plugin interactions involving authentication, rate limiting, and caching with different decision paths:

```mermaid theme={null}
graph TD
    A["Client Request"] --> B["Bifrost"]
    B --> C["Auth Plugin PreLLMHook"]
    C --> D{"Authenticated?"}
    D -->|No| E["Return Auth Error<br/>AllowFallbacks=false"]
    D -->|Yes| F["RateLimit Plugin PreLLMHook"]
    F --> G{"Rate Limited?"}
    G -->|Yes| H["Return Rate Error<br/>AllowFallbacks=nil"]
    G -->|No| I["Cache Plugin PreLLMHook"]
    I --> J{"Cache Hit?"}
    J -->|Yes| K["Return Cached Response"]
    J -->|No| L["Provider API Call"]
    L --> M["Cache Plugin PostLLMHook"]
    M --> N["Store in Cache"]
    N --> O["RateLimit Plugin PostLLMHook"]
    O --> P["Auth Plugin PostLLMHook"]
    P --> Q["Final Response"]

    E --> R["Skip Fallbacks"]
    H --> S["Try Fallback Provider"]
    K --> T["Skip Provider Call"]
```

## Execution Characteristics

Symmetric Execution Pattern:

* Pre-processing: Plugins execute in priority order (high to low)
* Post-processing: Plugins execute in reverse order (low to high)
* Rationale: Ensures proper cleanup and state management (last in, first out)

Performance Optimizations:

* Timeout Boundaries: Each plugin has configurable execution timeouts
* Panic Recovery: Plugin panics are caught and logged without crashing the system
* Resource Limits: Memory and CPU limits prevent runaway plugins
* Circuit Breaking: Repeated failures trigger plugin isolation

Error Handling Strategies:

* Continue: Use original request/response if plugin fails
* Fail Fast: Return error immediately if critical plugin fails
* Retry: Attempt plugin execution with exponential backoff
* Fallback: Use alternative plugin or default behavior

> Plugin Execution: [Request Flow →](by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md)
