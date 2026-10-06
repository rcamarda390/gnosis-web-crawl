---
title: "Plugins: **Lifecycle Phase Details**"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/plugins.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Plugins: **Lifecycle Phase Details**."
relates_to: ["bifrost-architecture-core-plugins", "bifrost-architecture-core-plugins-3"]
---

# Plugins

> Source: https://docs.getbifrost.ai/architecture/core/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Plugins: **Lifecycle Phase Details**.

## **Lifecycle Phase Details**

**Discovery Phase:**

* **Purpose:** Find and catalog available plugins
* **Sources:** Command line, environment variables, JSON configuration, directory scanning
* **Validation:** Basic existence and format checks
* **Output:** Plugin descriptors with metadata

**Loading Phase:**

* **Purpose:** Load plugin binaries into memory
* **Security:** Digital signature verification and checksum validation
* **Compatibility:** Interface implementation validation
* **Resource:** Memory and capability assessment

**Initialization Phase:**

* **Purpose:** Configure plugin with runtime settings
* **Timeout:** Bounded initialization time to prevent hanging
* **Dependencies:** External service connectivity verification
* **State:** Internal state setup and resource allocation

**Runtime Phase:**

* **Purpose:** Active request processing
* **Monitoring:** Continuous health checking and performance tracking
* **Recovery:** Automatic error recovery and degraded mode handling
* **Metrics:** Real-time performance and health metrics collection

> **Plugin Lifecycle:** [Plugin Management →](../../plugins/getting-started)

***

## **Request Processing Flow**

The plugin pipeline ensures consistent, predictable execution while maintaining high performance:

#### **Normal Execution Flow (No Short-Circuit)**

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

**Execution Order:**
