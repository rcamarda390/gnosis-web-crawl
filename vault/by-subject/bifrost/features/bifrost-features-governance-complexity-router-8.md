---
title: "Complexity Router: Classifier status and warmup"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/complexity-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Complexity Router: Classifier status and warmup."
relates_to: ["bifrost-features-governance-complexity-router", "bifrost-features-governance-complexity-router-7", "bifrost-features-governance-complexity-router-9"]
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/governance/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Complexity Router: Classifier status and warmup.

## Classifier status and warmup

Reference phrases are embedded in the background (**warmup**) whenever the configuration changes. Bifrost detects the embedding dimension automatically. Within a running process, unchanged phrase vectors are reused; changing provider or model re-embeds every phrase.

The badge in the UI header and `GET /api/routing/complexity-analyzer-status` report:

| State | Meaning |
| - | - |
| `disabled` | No semantic embedding configuration; no tier is ever published |
| `warming` | Reference phrases are being embedded (`loaded` / `total` tracks progress). If `serving_previous` is true, the previous generation continues routing requests. |
| `ready` | The classifier is serving the current configuration |
| `failed` | The desired configuration failed to warm. When `serving_previous` is true, the previous generation keeps serving while you fix the problem |

The status response never contains phrases, embeddings, or provider secrets.

It also reports where the classifier is keeping its vectors, which is worth checking whenever storage behaves unexpectedly:

| Field | Meaning |
| - | - |
| `storage_mode` | `embedded` or `vector_store` — where phrase vectors actually are, not what was requested. Setting `semantic.vector_store` to `vector_store` without a top-level `vector_store` configured falls back to `embedded`, and this is how you tell. The gateway also logs a warning when that happens. |
| `namespace` | The namespace the serving generation queries, for example `BifrostComplexityRouter_<hash>`. Each configuration gets its own; the vector store holds no phrase text, so this is the only handle on the records the classifier owns there. |
| `cached_phrases` | Phrase vectors held in memory for the configured provider and model. The cache is in-process only, so a restart empties it while the saved phrases look unchanged; `0` means the next save re-embeds every phrase however little changed. |

## Stored generations

Every configuration change mints a new fingerprinted generation and warms it before switching over. What happens to the previous one depends on where the vectors live:

* **Embedded storage** (and any node-local chromem store) reclaims the previous generation as soon as no request is still using it. Deleting a phrase removes its vector.
* **A shared vector store** cannot drop it immediately: another Bifrost node may still be serving that generation, and no node can observe another's state. Bifrost reclaims it in the background instead — each node records which generation it is using, and a periodic sweep removes only the generations no node has claimed. A generation a stale node is still serving stays until that node moves on or stops.

Reclamation needs no configuration. A node records the generation it is using as soon as it starts building it, not only once it is serving it, so a slow warmup cannot have its half-built namespace collected. Sweeps run every 15 minutes and a generation must additionally look unused on two consecutive passes before it is removed. A node's claim expires 10 minutes after its last heartbeat. In practice a generation is collected within about three quarters of an hour of falling out of use. Each reclaimed generation is logged.

You can also inspect what a store is holding, and remove something ahead of the sweep:

```bash theme={null}
# What generations exist, and which one is serving
curl http://localhost:8080/api/routing/complexity-analyzer-generations

# Remove a retired one now rather than waiting for the sweep
curl -X DELETE http://localhost:8080/api/routing/complexity-analyzer-generations/BifrostComplexityRouter_<hash>
```
