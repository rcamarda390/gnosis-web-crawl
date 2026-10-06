---
title: "Code Mode"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Code Mode."
relates_to: ["bifrost-mcp-code-mode-2"]
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Code Mode.

> AI writes Python to orchestrate tools. Reduces input token usage by up to 92.8% when using multiple MCP servers.

<Note>
  This feature is only available on `v1.4.0-prerelease1` and above.
</Note>

## Overview

**Code Mode** is a transformative approach to using MCP that solves a critical problem at scale:

> **The Problem:** When you connect 8-10 MCP servers (150+ tools), every single request includes all tool definitions in the context. The LLM spends most of its budget reading tool catalogs instead of doing actual work.

**The Solution:** Instead of exposing 150 tools directly, Code Mode exposes just **four generic tools**. The LLM uses those tools to write Python code (Starlark) that orchestrates everything else in a sandbox.

## The Impact

Compare a workflow across 5 MCP servers with \~100 tools:

**Classic MCP Flow:**

* 6 LLM turns
* 100 tools in context **every turn** (600 tool-definition tokens)
* All intermediate results flow through the model

**Code Mode Flow:**

* 3-4 LLM turns
* Only 4 tools + definitions on-demand
* Intermediate results processed in sandbox

**Result: Up to 92.8% fewer input tokens, 92.2% lower estimated cost, and around 40% faster execution in large MCP deployments.**

## Benchmark Results

Bifrost Code Mode was benchmarked against classic MCP across three controlled rounds with increasing MCP footprint. Each round used the same query set with Code Mode off and on.

| Round | MCP footprint | Pass rate, classic MCP | Pass rate, Code Mode | Input tokens, classic MCP | Input tokens, Code Mode | Input token change | Est. cost, classic MCP | Est. cost, Code Mode | Cost change |
| - | - | - | - | - | - | - | - | - | - |
| 1 | 96 tools / 6 servers | 64/64 (100%) | 64/64 (100%) | 19.9M | 8.3M | -58.2% | \$104.04 | \$46.06 | -55.7% |
| 2 | 251 tools / 11 servers | 64/65 (98.5%) | 65/65 (100%) | 35.7M | 5.5M | -84.5% | \$180.07 | \$29.80 | -83.4% |
| 3 | 508 tools / 16 servers | 65/65 (100%) | 65/65 (100%) | 75.1M | 5.4M | -92.8% | \$377.00 | \$29.00 | -92.2% |

<Frame>
  <img src="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/mcp-codemode-tokens-diff.png?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=e5910cdf726a82a48a2fa300dc4c68e2" alt="Code Mode input token usage compared to classic MCP as tool count increases" width="1594" height="728" data-path="media/mcp-codemode-tokens-diff.png" />
</Frame>

At around 500 tools, Code Mode reduced average input tokens per query by roughly **14x**: from **1.15M** tokens to **83K** tokens. See the [Bifrost MCP Gateway benchmark writeup](https://www.getmaxim.ai/bifrost/blog/bifrost-mcp-gateway-access-control-cost-governance-and-92-lower-token-costs-at-scale), or explore the [complete benchmark report](https://github.com/maximhq/bifrost-benchmarking/blob/main/mcp-code-mode-benchmark/benchmark_report.md).

<Frame>
  <img src="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/mcp-codemode-cost-diff.png?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=ba91170ec120ab49bffeb02deb5d433a" alt="Code Mode estimated cost compared to classic MCP as tool count increases" width="1620" height="724" data-path="media/mcp-codemode-cost-diff.png" />
</Frame>

Code Mode provides four meta-tools to the AI:

## Benchmark Results (cont. 1)

1. **`listToolFiles`** - Discover available MCP servers
2. **`readToolFile`** - Load Python stub signatures on-demand
3. **`getToolDocs`** - Get detailed documentation for a specific tool
4. **`executeToolCode`** - Execute Python code with full tool bindings

## When to Use Code Mode

**Enable Code Mode if you have:**

* ✅ 3+ MCP servers connected
* ✅ Complex multi-step workflows
* ✅ Concerned about token costs or latency
* ✅ Tools that need to interact with each other

**Keep Classic MCP if you have:**

* ✅ Only 1-2 small MCP servers
* ✅ Simple, direct tool calls
* ✅ Very latency-sensitive use cases (though Code Mode is usually faster)

**You can mix both:** Enable Code Mode for "heavy" servers (web, documents, databases) and keep small utilities as direct tools.

***
