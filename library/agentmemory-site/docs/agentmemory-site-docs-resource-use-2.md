---
title: "Resource use: Memory and CPU"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/resource-use.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Resource use: Memory and CPU."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-resource-use.md
---

# Resource use

> Source: https://www.agent-memory.dev/docs/resource-use.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Resource use: Memory and CPU.

## Memory and CPU

The repository has no capacity benchmark for memory use. One recorded test point exists: with a 20-record test store, the combined worker and service RSS after a restart was about 180 MB (181,488 KiB). Treat this as a single point, not a requirement. Memory grows with the store size, the vector index, and the embedding model if you use EMBEDDING\_PROVIDER=local.
The worker watches its own health. agentmemory status and the viewer's Health tab show these alerts:
| Alert | Condition |
| - | - |
| Memory warning | Heap above 80% of the heap limit, and RSS at 512 MiB or more |
| Memory critical | Heap above 95% of the heap limit, and RSS at 512 MiB or more |
| CPU warning or critical | CPU above 80% or above 90%, relative to all cores |
| Event loop lag | Above 100 ms (warning) or 500 ms (critical) |
For a memory alert, the status page suggests a restart. If memory climbs back, raise the Node.js heap limit with NODE\_OPTIONS=--max-old-space-size=4096. On Linux, the CLI starts the workers with MALLOC\_ARENA\_MAX=2 to limit memory fragmentation.
These settings limit what agentmemory keeps, and so how far memory use can grow:
| Setting | Limit |
| - | - |
| MAX\_OBS\_PER\_SESSION | Observations stored for one session (500) |
| AGENTMEMORY\_CAPTURE\_OUTPUT\_MAX | Characters of tool output kept for one observation (8000) |
| AGENTMEMORY\_CAPTURE\_INBOX\_MAX | Pending captures held before new ones are refused (10000) |
| AGENTMEMORY\_VECTOR\_BACKFILL\_MAX | Records embedded by a full backfill in one start (500) |
The keyword index is held in memory and built again at every start, so a larger store uses more memory and takes longer to start. With EMBEDDING\_PROVIDER unset, no embedding model is loaded.
LLM work (summaries, consolidation, graph extraction) runs on your provider, not on this machine, unless you point OPENAI\_BASE\_URL at a local model server. See [Models](by-subject/agentmemory-site/docs/agentmemory-site-docs-models.md).

## Memory and CPU (cont. 1)

EMBEDDING\_PROVIDER=local loads a small quantized embedding model (Xenova/all-MiniLM-L6-v2) inside the agentmemory worker. agentmemory does not select a GPU for it. A local LLM server such as Ollama or LM Studio is a separate program, and its memory and GPU use are its own.

## Containers and hosting

The repository ships one [Dockerfile](https://github.com/rohitg00/agentmemory/blob/main/deploy/Dockerfile), a Docker Compose file, a prebuilt image (ghumarerohit/agentmemory), and templates for Fly.io, Railway, Render, and Coolify. See [Self-host and deploy](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-deploy.md), [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md) and the [Docker recipe](by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-docker.md).
The repository has no Kubernetes manifests or Helm chart. The image runs the full stack in one container and keeps all state on /data. If you write your own manifests, run one replica, mount a persistent volume at /data, and set AGENTMEMORY\_SECRET explicitly.
