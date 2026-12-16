---
title: "Plugins: Lifecycle Phase Details"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Lifecycle Phase Details."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-plugins-3.md
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Lifecycle Phase Details.

## Lifecycle Phase Details

Discovery Phase:

* Purpose: Find and catalog available plugins
* Sources: Command line, environment variables, JSON configuration, directory scanning
* Validation: Basic existence and format checks
* Output: Plugin descriptors with metadata

Loading Phase:

* Purpose: Load plugin binaries into memory
* Security: Digital signature verification and checksum validation
* Compatibility: Interface implementation validation
* Resource: Memory and capability assessment

Initialization Phase:

* Purpose: Configure plugin with runtime settings
* Timeout: Bounded initialization time to prevent hanging
* Dependencies: External service connectivity verification
* State: Internal state setup and resource allocation

Runtime Phase:

* Purpose: Active request processing
* Monitoring: Continuous health checking and performance tracking
* Recovery: Automatic error recovery and degraded mode handling
* Metrics: Real-time performance and health metrics collection

> Plugin Lifecycle: [Plugin Management →](by-subject/bifrost/plugins/bifrost-plugins-getting-started.md)

## Request Processing Flow

The plugin pipeline ensures consistent, predictable execution while maintaining high performance:

#### Normal Execution Flow (No Short-Circuit)

```mermaid theme={null}
sequenceDiagram
    participant Client
    participant Bifrost
    participant Plugin1
    participant Plugin2
    participant Provider

    Client->>Bifrost: Request
    Note over Bifrost,Plugin2: PreRequestHook phase (once per request, before any fan-out)
    Bifrost->>Plugin1: PreRequestHook(request)
    Plugin1-->>Bifrost: routed request
    Bifrost->>Plugin2: PreRequestHook(request)
    Plugin2-->>Bifrost: routed request
    Note over Bifrost,Plugin2: PreLLMHook phase (per provider attempt)
    Bifrost->>Plugin1: PreLLMHook(request)
    Plugin1-->>Bifrost: modified request
    Bifrost->>Plugin2: PreLLMHook(request)
    Plugin2-->>Bifrost: modified request
    Bifrost->>Provider: API Call
    Provider-->>Bifrost: response
    Bifrost->>Plugin2: PostLLMHook(response)
    Plugin2-->>Bifrost: modified response
    Bifrost->>Plugin1: PostLLMHook(response)
    Plugin1-->>Bifrost: modified response
    Bifrost-->>Client: Final Response
```

Execution Order:

## Request Processing Flow (cont. 1)

1. PreRequestHooks (per-request, registration order 1 → 2 → N): the routing phase. Plugins decide which provider/model the request goes to. Mutations to req.Provider/req.Model/req.Fallbacks commit to the shared request and are observed by every subsequent phase and every fallback attempt. There is no short-circuit. Plugin errors are non-blocking — logged as warnings and the pipeline continues to the next plugin. After all PreRequestHooks have run, the core validates req.Provider: an unresolved provider returns a 400 to the caller.
2. PreLLMHooks (per attempt, registration order 1 → 2 → N): pre-call transforms — caching, validation, content modification. May short-circuit with a synthetic response.
3. Provider Call: if no short-circuit occurred.
4. PostLLMHooks (per attempt, reverse order N → 2 → 1): response transforms — error recovery, logging, observability.

Per-request vs per-attempt: PreRequestHook runs exactly once at the top of handleRequest / handleStreamRequest, before any provider call. PreLLMHook and PostLLMHook run once per provider attempt — so if the primary call fails and a fallback fires, PreLLMHook and PostLLMHook run again on the fallback, but PreRequestHook does not. This is what makes PreRequestHook the right place for routing decisions: the decision is committed once and applies uniformly to the primary attempt and every fallback.

> [!NOTE]
>
> When to use which hook:
>
> * PreRequestHook → routing decisions (governance rules, load balancing, model-catalog provider resolution). Mutations to req.Provider/req.Model/req.Fallbacks stick.
> * PreLLMHook → per-attempt transforms (semantic-cache lookups, request validation, content rewrites). Mutations to provider/model are intentionally no-ops here.
> * PostLLMHook → per-attempt response handling (caching writes, logging, error recovery).

#### Short-Circuit Response Flow (Cache Hit)
