---
title: "Agent memory benchmarks"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/benchmarks
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agent memory benchmarks."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-benchmarks-2.md
---

# Agent memory benchmarks

> Source: https://www.agent-memory.dev/benchmarks · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent memory benchmarks.

Compare what six systems retrieved on HotpotQA and LoCoMo. See [answers at 200 tokens](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) or [explore eight benchmark suites](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md).

## Best local evidence coverage on HotpotQA and LoCoMo

[Download results](https://www.agent-memory.dev/retrieval-0.9.37.json)

Each dataset has three scores per tool, one for the first five results and one each for the first 400 and 1,200 tokens. A question counts only if the tool retrieved every supporting sentence or turn. We compared the AgentMemory 0.9.37 candidate with archived local runs.

| Tool | Top 5 | 400 tokens | 1,200 tokens |
| --- | --- | --- | --- |
| AgentMemory | 94% (188 of 200) | 87.5% (175 of 200) | 96.5% (193 of 200) |
| Mem0 | 85% (170 of 200) | 72.5% (145 of 200) | 96% (192 of 200) |
| Supermemory Local | 76% (152 of 200) | 66.5% (133 of 200) | 91% (182 of 200) |
| LangGraph | 79% (158 of 200) | 69% (138 of 200) | 94% (188 of 200) |
| Hindsight | 61% (122 of 200) | 39.5% (79 of 200) | 91.5% (183 of 200) |
| SQLite FTS5 | 73.5% (147 of 200) | 55.5% (111 of 200) | 91.5% (183 of 200) |
| AgentMemory 0.9.36 | 71.5% (143 of 200) | 59% (118 of 200) | 90% (180 of 200) |

HotpotQA200 questions

| Tool | Top 5 | 400 tokens | 1,200 tokens |
| --- | --- | --- | --- |
| AgentMemory | 56.11% (859 of 1531) | 63.88% (978 of 1531) | 74% (1133 of 1531) |
| Mem0 | 53.69% (822 of 1531) | 59.7% (914 of 1531) | 70.61% (1081 of 1531) |
| Supermemory Local | 44.42% (680 of 1531) | 55.52% (850 of 1531) | 67.6% (1035 of 1531) |
| LangGraph | 43.83% (671 of 1531) | 54.41% (833 of 1531) | 68.91% (1055 of 1531) |
| Hindsight | 22.86% (350 of 1531) | 36.25% (555 of 1531) | 62.18% (952 of 1531) |
| SQLite FTS5 | 42.78% (655 of 1531) | 50.16% (768 of 1531) | 61.33% (939 of 1531) |
| AgentMemory 0.9.36 | 49.51% (758 of 1531) | 57.54% (881 of 1531) | 69.63% (1066 of 1531) |

LoCoMo1,531 questions

HotpotQA · Multi-hop14 Dec 2026

## Evidence coverage

82% 369 of 450 questions had complete evidence within 200 tokens. The previous selector covered 363.

- Both versions 357
- Gained 12
- Lost 6
- Neither 75

Each square is one question. We counted a hit only if the excerpt included every supporting sentence. Both versions selected from the same five passages.

376 tokens would fit the longest local prompt at this setting (312 tokens) plus the full 64-token answer allowance.

[Read the study](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md) [Download study JSON](https://www.agent-memory.dev/multi-hop-evidence.json)
