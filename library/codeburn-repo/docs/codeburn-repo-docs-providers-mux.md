---
title: "Mux"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/mux.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Mux."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-mux-2.md
---

# Mux

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/mux.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Mux.

[coder/mux](https://github.com/coder/mux) — Coder's desktop/CLI app for parallel agentic development. Mux makes its own LLM API calls (via the Vercel AI SDK) and records per-turn token usage natively, so codeburn reads it directly.

- Source: src/providers/mux.ts
- Loading: eager (src/providers/index.ts:13)
- Test: tests/providers/mux.test.ts

## Where it reads from

| Order | Path |
|---|---|
| 1 | $CODEBURN_MUX_DIR (codeburn-only override) |
| 2 | $MUX_ROOT (mux's own override) |
| 3 | ~/.mux (default) |

Session files: <root>/sessions/<workspaceId>/chat.jsonl, plus each spawned sub-agent's own transcript at <root>/sessions/<workspaceId>/subagent-transcripts/<childTaskId>/chat.jsonl (see Quirks). Dev builds of mux use ~/.mux-dev and an older install may use ~/.cmux (migrated to ~/.mux); point CODEBURN_MUX_DIR/MUX_ROOT at those if needed.

The human-readable project name is resolved from <root>/config.json (shape: { projects: Array<[projectPath, { workspaces: [{ id }] }] > }); the directory under sessions/ is the workspaceId, matched against workspace.id. Falls back to the raw workspaceId when there's no mapping.

## Storage format

JSONL, one MuxMessage per line. Token usage rides on each assistant message's metadata.usage ({ inputTokens, outputTokens, reasoningTokens, cachedInputTokens }, typed z.any() upstream so it's read defensively). Tool calls and the user prompt are parts[] entries (dynamic-tool / text).

## Pricing

Cost is recomputed locally via calculateCost (mux and codeburn both price from the LiteLLM snapshot). On-disk model strings are provider:modelId (e.g. anthropic:claude-opus-4-8); the provider: prefix is stripped at parse time so the stored model is the bare LiteLLM id. This matters because codeburn's canonicalizer (getCanonicalName) only strips slash-style prefixes, and parser.ts re-prices from the stored model after the cache round-trip — a colon-prefixed model would price at $0 and render raw in the breakdown.

Token decomposition matches mux's own displayUsage.ts (AI SDK v6 semantics):

- inputTokens is inclusive of cache-read and cache-creation → input = inputTokens − cachedInputTokens − cacheCreation.
- outputTokens is inclusive of reasoning → output = outputTokens − reasoning; reasoning bills at the output rate, so it's folded back into the output arg of calculateCost.
- Cache-creation tokens are provider-specific: read from metadata.providerMetadata.anthropic.cacheCreationInputTokens.

## Caching

None at the provider level.

## Deduplication

Per mux:<workspaceId>:<message.id>. message.id is required by mux's schema; for corrupt id-less lines it falls back to the (unique) line index.
