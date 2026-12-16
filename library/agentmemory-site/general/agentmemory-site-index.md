---
title: "persistent memory   across your agents."
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use persistent memory   across your agents.."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-index-2.md
---

# persistent memory   across your agents.

> Source: https://www.agent-memory.dev/ · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use persistent memory   across your agents..

Start in Claude Code. Continue in Codex. Review the change in Grok Build. Your project decisions and fixes stay on your machine, ready for the next agent.

[Compare tools](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

[Read the docs](by-subject/agentmemory-site/general/agentmemory-site-docs.md) [54 MCP tools](https://github.com/rohitg00/agentmemory#mcp-server) [No API key required](by-subject/agentmemory-site/general/agentmemory-site-security.md)

localhost:3113Recorded tour [Open the recorded tour in a new tab](https://www.agent-memory.dev/demo-light.mp4)

Explore the local viewer

- Overview
- Memory search
- Crystals
- Knowledge graph

atlas-webExample

Claude Code saves the fix Mon · 14:08

Sign-in failed after 15 minutes. Claude Code fixed token refresh and saved the test command with the change.

Project memory

Session tokens expire after 15 minutes.

Filesrc/auth/refresh.ts

Testnpm test -- auth

One memory for 60+ agents and clients [Browse all 60 setups](by-subject/agentmemory-site/general/agentmemory-site-agents.md)

- Claude Code
- Codex CLI
- Copilot CLI
- Grok Build
- Antigravity CLI
- OpenCode
- Devin CLI
- OpenClaw
- Hermes
- pi
- OpenHuman
- Kimi Code CLI
- Claude Desktop
- Warp
- Zed
- Cline
- Continue
- Droid
- Kiro
- Qwen Code
- DeepSeek Harness
- Roo Code
- Kilo Code
- Goose
- Aider
- Amazon Q Developer
- AstrBot
- Augment Code
- Code Studio
- Cortex Code
- Crush
- Deep Agents Code
- Dexto
- Docker Agent
- ForgeCode
- IBM Bob
- Jan
- Junie
- LM Studio
- Mistral Vibe
- Neovate Code
- OpenHands CLI
- Pochi
- Rovo Dev CLI
- Tabnine CLI
- VS Code
- Xum

- [30,944GitHub stars](https://github.com/rohitg00/agentmemory/stargazers)
- [840KTotal npm downloads](https://www.npmjs.com/package/@agentmemory/agentmemory)
- [92GitHub contributors](https://github.com/rohitg00/agentmemory/graphs/contributors)
- [60+agents and clients](by-subject/agentmemory-site/general/agentmemory-site-agents.md)

Featured in

## persistent memory   across your agents. (continued 1)

- [](https://trendshift.io/repositories/25123)
- [Agentic AI FoundationLinux Foundation backed](https://aaif.io/)
- [](https://trendshift.io/repositories/25123)
- [AlphaSignalTechnical deep-dive, 180K subscribers](https://alphasignalai.substack.com/p/how-agentmemory-works-and-how-to)
- [](https://www.producthunt.com/products/agent-memory-dev/launches/agentmemory?embed=true&utm_source=badge-top-post-badge&utm_medium=badge&utm_campaign=badge-agentmemory)
- [OpenUKAI Openness 2026 case study](https://openuk.uk/report/aiopenness2026/)
- [](https://trendshift.io/repositories/25123?utm_source=repository-badge&utm_medium=badge&utm_campaign=badge-repository-25123)

## Search without an API key

Find a file by name or enable local embeddings to search by meaning.

memory\_smart\_searchBM25 · no key

auth refresh

1. Rotate refresh tokens on every usememory0.91
2. Edit src/auth/refresh.tsobservation0.84
3. Refresh fails after a clock skewlesson0.77
4. Run auth tests before pushingmemory0.62

[retrieval evaluation](by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md)

## Local by default

The local API requires a secret and listens on your machine. You can also host it on your own server.

bind 127.0.0.1auth on

- POST 127.0.0.1:3111/agentmemory/mcp401no token
- POST 127.0.0.1:3111/agentmemory/mcp200Bearer secret
- POST .../mcp Origin: evil.example403origin not allowed

[security model](by-subject/agentmemory-site/general/agentmemory-site-security.md)

## Keep context after compaction

On supported integrations, enable the PreCompact hook to restore memory context around compaction.

[what your agent gets](by-subject/agentmemory-site/general/agentmemory-site-how-it-works.md)

How it works

## From a bug fix to the next session.

Follow a login fix through two example sessions. Pick a step to see what gets saved and what the next agent receives.

## The login bug

A developer fixes a session timeout on Monday. With capture hooks enabled, the agent sends each tool call to the local server on port 3111.

Agent sessionMonday · 14:02

PromptLogin fails after about 15 minutes.

Readsrc/auth/session.ts

Testnpm test -- auth · 2 failed

Editsrc/auth/refresh.ts

Testnpm test -- auth · 41 passed
