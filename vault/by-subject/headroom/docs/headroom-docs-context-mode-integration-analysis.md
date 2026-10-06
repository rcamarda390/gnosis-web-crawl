---
title: "context-mode → Headroom: enterprise plugin & variant analysis"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/context-mode-integration-analysis.md
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use context-mode → Headroom: enterprise plugin & variant analysis."
relates_to: ["headroom-docs-context-mode-integration-analysis-2"]
---

# context-mode → Headroom: enterprise plugin & variant analysis

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/context-mode-integration-analysis.md · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use context-mode → Headroom: enterprise plugin & variant analysis.

Analysis date: 2026-07-29. Sources: `/Users/tcms/demo/context-mode` @ v1.0.169, `/Users/tcms/demo/headroom` @ main.

---

## 1. Bottom line

context-mode and Headroom attack the same cost problem at **two different layers**, and they do not
overlap where it matters:

| | context-mode | Headroom |
|---|---|---|
| Interception point | agent **tool-call boundary** (host hooks + MCP) | model **API boundary** (proxy / SDK / MCP) |
| Position relative to context | **pre-context** — data never enters | **in-context** — data already entered, gets squeezed |
| Mechanism | admission control: block, redirect, sandbox, externalize | compression: crush, cache, retrieve |
| Touches the wire request | never | always |
| Loss | lossless (full content in FTS5, queryable) | lossy squeeze + hash rehydrate |

Headroom's own realignment doc identifies its correct compression target as the **live zone**:
"latest user message content + latest `tool_result` + latest `function_call_output` + latest
`local_shell_call_output`" (`REALIGNMENT/00-overview.md`, Phase B).

**That is precisely the payload context-mode intercepts one layer earlier.** Headroom Phase B is
building a Rust engine to compress the latest tool result *after* it hits the wire. context-mode
stops that tool result from being produced at all. These are complements, not competitors — and the
upstream position is strictly cheaper: nothing to compress, nothing to cache-invalidate, no
token-validation fallback needed.

Three strategic unlocks, in order of value:

## 1. Bottom line (cont. 1)

1. **Cache safety.** Headroom's #1 identified bug class is prompt-cache busting from request
   mutation (5 top-tier cache-killer bugs, `REALIGNMENT/00-overview.md`). context-mode has
   *structurally zero* cache-bust risk because it never touches the request body.
2. **Subscription safety.** The realignment flags "fingerprint-class subscription-revocation
   risks" from `X-Headroom-*` header leakage, `anthropic-beta` mutation and re-serialization on
   OAuth/subscription CLIs. A hook-layer product carries none of this — it is invisible to the
   upstream. This is a *deployable-where-the-proxy-can't-go* capability.
3. **Proxy-free deployment.** Headroom's value today requires being in the API path
   (`127.0.0.1:8787`). Verified live this session: with the proxy down, `headroom_stats` returns all
   zeros and `headroom_compress` no-ops. Enterprises that cannot reroute model traffic (TLS trust,
   egress policy, subscription auth) currently get nothing. context-mode's hook+MCP model needs no
   interposition.

Zero references to context-mode exist in the Headroom tree today — clean slate.

---

## 2. context-mode: portable IP inventory

41,617 lines of TypeScript, 11 MCP tools, 18 host adapters, npm-distributed
(`context-mode@1.0.169`, 8 runtime deps, esbuild-bundled).

Ranked by *how hard it would be for Headroom to rebuild*:
