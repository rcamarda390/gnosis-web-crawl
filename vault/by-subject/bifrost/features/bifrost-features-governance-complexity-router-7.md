---
title: "Complexity Router: Configuration (cont. 6)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/complexity-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Complexity Router: Configuration (cont. 6)."
relates_to: ["bifrost-features-governance-complexity-router", "bifrost-features-governance-complexity-router-6", "bifrost-features-governance-complexity-router-8"]
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/governance/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Complexity Router: Configuration (cont. 6).

## Configuration (cont. 6)

    <Note>
      `min_similarity` is compared against the vector store backend's own similarity scale, which is not identical across backends: chromem, Qdrant, Pinecone, and Redis report raw cosine similarity, while Weaviate reports certainty ((cosine+1)/2). Retune the floor when switching backends.
    </Note>

    ### Where phrase vectors live

    `semantic.vector_store` decides whether the classifier keeps its reference-phrase vectors to itself or shares them.

    The column below describes `vector_store` backed by a **shared** backend — Qdrant, Weaviate, Redis, or Pinecone. Chromem is a special case covered underneath.

    | | `embedded` | `vector_store` (shared backend) |
    | - | - | - |
    | Scope | One node | Shared by every node pointed at the same backend |
    | Restart | Re-embeds every phrase | Re-embeds nothing — the existing generation is adopted |
    | Saving a config change | Each node embeds independently | One node embeds; the rest adopt what it wrote (requires a KV store — see below) |
    | Retired generations | Dropped as soon as no request needs them | Reclaimed by the background sweep once no node claims them |

    `embedded` is the right default for a single node: it needs no external service, and the cost of re-embedding on restart is bounded by your phrase count. Prefer `vector_store` with a shared backend when you run more than one Bifrost, or when your phrase lists are large enough that re-embedding on every restart is worth avoiding.

    Sharing the embedding work across a save depends on nodes being able to see one another's progress, which they do through Bifrost's shared KV store. Without one configured, every node still adopts an already-warmed generation on restart, but a save makes each of them embed the phrase set independently — correct, and as costly as `embedded`.

## Configuration (cont. 7)

    **Chromem is the exception.** Selecting `vector_store` while the top-level `vector_store` is Chromem gives none of the sharing above: Chromem runs in-process, so each node still keeps its own copy, and nodes never adopt one another's generations. It does survive restarts, but only when `path` is set — without one it is memory-only and starts empty, re-embedding every phrase exactly as `embedded` does. Use it when you want on-disk persistence on a single node, not to share vectors between nodes.

    <Note>
      Vectors are shared, but configuration is not. In deployments without cluster gossip, saving a configuration change reloads the node that served the request; other nodes keep serving their existing generation until they restart. Those nodes continue to work — their generation stays in the vector store and is protected from reclamation while they are using it — but they will not pick up the new phrases until they reload.
    </Note>

    <Note>
      When using Pinecone, the configured index dimension must match the embedding model's output dimension. Pinecone namespaces do not have independent dimensions, so changing to a model with a different dimension requires a separate Pinecone index and an updated `index_host`. Qdrant, Weaviate, and Redis create dimension-specific namespaces automatically.
    </Note>
  </Tab>
</Tabs>

***
