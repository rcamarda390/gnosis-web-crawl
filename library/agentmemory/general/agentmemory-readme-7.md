---
title: "agentmemory README: Docker Sandboxes (cont. 6)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Docker Sandboxes (cont. 6)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-6.md
  - by-subject/agentmemory/general/agentmemory-readme-8.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Docker Sandboxes (cont. 6).

## Docker Sandboxes (cont. 6)

<p align="center">
  <img src="assets/diagrams/pipeline.svg" alt="Memory pipeline: PostToolUse captures, filters, stores, compresses and indexes each tool call. Stop and SessionEnd write summaries. SessionStart builds a profile, runs hybrid search within a token budget and can inject context." width="100%" />
</p>

<p align="center">
  <img src="assets/diagrams/stack.svg" alt="agentmemory as layers: your agents, hooks, MCP and REST, the agentmemory server, four memory tiers, three recall streams, and the file state store on your machine." width="80%" />
</p>

## Data storage

Memories stay outside your repository by default:

| Platform | Data directory |
|---|---|
| macOS | ~/Library/Application Support/agentmemory |
| Linux | $XDG_DATA_HOME/agentmemory or ~/.local/share/agentmemory |
| Windows | %APPDATA%\agentmemory |

For instance 0, an existing ./data/state_store.db is reused only while the platform directory holds no sessions or memories. Once it does, the platform directory is used and the CLI warns at startup. Choose another directory with --data-dir <path> or AGENTMEMORY_DATA_DIR. Keep the same directory when restarting or upgrading.

```bash
agentmemory --data-dir ~/.agentmemory-projects/main
agentmemory --instance 1
```

--instance 1 uses an instance-1 subdirectory, API port 3211 and viewer port 3213. See [storage and backups](by-subject/agentmemory/docs/agentmemory-docs-reliability-state-storage.md) for Redis and backend migration.

Latest release notes: [CHANGELOG.md](https://github.com/rohitg00/agentmemory/blob/v0.9.36/CHANGELOG.md).

## What's new in 0.9.36

- Share a project across agents. [Workspaces](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) give each client its own credentials. Keep records private or grant a team access. Scheduled workers can claim jobs and report results.
- Trace a search result to its source. Workspace search returns supporting passages. File history includes structured observations alongside Markdown.
- Check the viewer connection. The viewer distinguishes a rejected secret from an offline server. Saving a secret across tabs is optional.
- Test a handoff. Run the [eight-suite workspace smoke test](https://github.com/rohitg00/agentmemory/blob/v0.9.36/eval/README.md#test-workspaces-across-all-eight-benchmarks) with local fixtures and stubs.

[Upgrade notes and changes](https://github.com/rohitg00/agentmemory/blob/v0.9.36/CHANGELOG.md#0936--2026-12-13).

<h2 id="benchmarks"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-benchmarks.svg"><img src="assets/tags/section-benchmarks.svg" alt="Benchmarks" height="32" /></picture></h2>

[Explore benchmarks](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md) or [run the suites from source](by-subject/agentmemory/docs/agentmemory-docs-benchmarks-readme.md). Compare the same dataset, retrieval budget and scoring rules. A source match measures retrieval. Answer quality requires a reader and scoring step.

Useful recall without a model API. On LongMemEval-S, AgentMemory's keyless BM25 component found at least one relevant source for 96.2% of answerable questions and every required source for 84.7%.

| LongMemEval-S, top 5 distinct sessions | AgentMemory BM25 | Lexical baseline |
|---|---:|---:|
| Every required source found (strict recall-all@5) | 84.7% | 72.1% |
| At least one relevant source found (any-hit@5) | 96.2% | 88.7% |

That is 12.6 percentage points higher complete-source retrieval than the lexical baseline on the same inputs, with no embedding model or paid API. Measured on 2026-10-28: 500 questions per adapter, 470 answerable, 30 excluded from retrieval scoring, zero execution failures.
