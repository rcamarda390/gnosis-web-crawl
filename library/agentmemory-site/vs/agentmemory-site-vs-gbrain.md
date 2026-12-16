---
title: "agentmemory vsGBrain"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/gbrain
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsGBrain."
relates_to:
---

# agentmemory vsGBrain

> Source: https://www.agent-memory.dev/vs/gbrain · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsGBrain.

A pricing change appears in meeting notes and a pull request. Do you want to follow links between notes or reconstruct the implementation?

We haven’t run GBrain on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

PrecisionMemBench External test by Tenure · 2 tools · September 2026

### Single-turn cases passed

- GBrain11 / 770 / 43 active
- agentmemory9 / 770 / 43 active

Tenure tested its own product alongside ten others. Only 43 of the 77 cases required a search for relevant memories. The full set also includes checks on structure and cases where returning nothing was correct.

Tenure tested [agentmemory 0.9.29](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/wrappers/agentmemory/docker-compose.yml#L6-L8). On a Kubernetes question it found the right memory first, but failed because it returned 17 unrelated memories too.

[Full results ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/README.md#single-turn-results) [Kubernetes example ↗](https://github.com/tenurehq/precisionMemBench/blob/61a712a1754e7d27b6dee42da32a2c214b003ece/test-results/baseline/retrieval-report-agentmemory.json#L185-L238)

## agentmemory vsGBrain (continued 1)

| Topic | agentmemory | GBrain |
| --- | --- | --- |
| When to choose | Inspect the edits, tool calls and tests that turned a pricing decision into code. | Index a Markdown folder and follow links from the pricing note back to the meetings that mention it. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Local installation, self-hosted PostgreSQL or managed service Source for GBrain Deployment](https://github.com/garrytan/gbrain) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Index Markdown files and turn wiki links and frontmatter into graph edges Source for GBrain Capture](https://github.com/garrytan/gbrain) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [Search keywords and graph links, with optional vector search Source for GBrain Retrieval](https://github.com/garrytan/gbrain) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [PGlite by default or PostgreSQL with pgvector Source for GBrain Storage](https://github.com/garrytan/gbrain) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [CLI and MCP for Claude Code, Codex, Cursor and ChatGPT Source for GBrain Integrations](https://github.com/garrytan/gbrain) |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [MIT for the project. Managed hosting is separate. Source for GBrain License](https://github.com/garrytan/gbrain) |

## agentmemory vsGBrain (continued 2)

| Topic | agentmemory | GBrain |
| --- | --- | --- |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [GBrain docs ↗](https://github.com/garrytan/gbrain) |

agentmemory and GBrain compared
