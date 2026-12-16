---
title: "Compare memory tools: Single-turn cases passed"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Compare memory tools: Single-turn cases passed."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-vs.md
  - by-subject/agentmemory-site/general/agentmemory-site-vs-3.md
---

# Compare memory tools

> Source: https://www.agent-memory.dev/vs · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Compare memory tools: Single-turn cases passed.

## Single-turn cases passed

- [Tenure](by-subject/agentmemory-site/vs/agentmemory-site-vs-tenure.md)77 / 7743 / 43 active
- [YourMemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-yourmemory.md)21 / 770 / 43 active
- [AtomicMemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-atomicmemory.md)16 / 775 / 43 active
- [Supermemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-supermemory.md)15 / 772 / 43 active
- [GBrain](by-subject/agentmemory-site/vs/agentmemory-site-vs-gbrain.md)11 / 770 / 43 active
- [Hindsight](by-subject/agentmemory-site/vs/agentmemory-site-vs-hindsight.md)11 / 770 / 43 active
- agentmemory9 / 770 / 43 active
- [Cognee](by-subject/agentmemory-site/vs/agentmemory-site-vs-cognee.md)9 / 770 / 43 active
- [Mem0](by-subject/agentmemory-site/vs/agentmemory-site-vs-mem0.md)9 / 770 / 43 active
- [Zep](by-subject/agentmemory-site/vs/agentmemory-site-vs-zep.md)9 / 770 / 43 active
- [A-MEM](by-subject/agentmemory-site/vs/agentmemory-site-vs-a-mem.md)7 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

In the same test, the Open Knowledge Format baseline passed 36 cases (18 active) and the vector baseline passed 11 (none active).

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## Compare features

[Deployment](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [Capture](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [Retrieval](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [Storage](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [Integrations](by-subject/agentmemory-site/general/agentmemory-site-vs.md) [License](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

35 comparisons for deployment

## [agentmemory explained](by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md)

Sharing project history across agents

[Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy)

## [A-MEMExternal test compared with agentmemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-a-mem.md)

Experimenting with links between memory notes

[Python package installed from the research repository Source for A-MEM Deployment](https://github.com/agiresearch/A-mem)

## [AtomicMemoryExternal test compared with agentmemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-atomicmemory.md)

Correcting facts as information changes

[Docker deployment of Core or managed cloud Source for AtomicMemory Deployment](https://github.com/atomicstrata/atomicmemory)

## [AWS AgentCore Memory compared with agentmemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-agentcore.md)

Carrying customer context across AWS agent sessions

[Managed memory service in Amazon Bedrock AgentCore Source for AWS AgentCore Memory Deployment](https://aws.amazon.com/bedrock/agentcore/pricing/)

## [Backboard.io compared with agentmemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-backboard.md)

Sharing preferences across an assistant’s threads

[Hosted API for assistants, messages and conversation threads Source for Backboard.io Deployment](https://docs.backboard.io/index)

## [Basic Memory compared with agentmemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-basic-memory.md)

Sharing editable Markdown notes with agents

[Local install or a hosted workspace with optional sync Source for Basic Memory Deployment](https://github.com/basicmachines-co/basic-memory#basic-memory-cloud)

## [Beads compared with agentmemory](by-subject/agentmemory-site/vs/agentmemory-site-vs-beads.md)

Tracking dependencies between agent tasks

[Local CLI with an embedded database or a separate Dolt server Source for Beads Deployment](https://github.com/gastownhall/beads)
