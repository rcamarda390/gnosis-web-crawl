---
title: "Claude: Pricing"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/claude.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Claude: Pricing."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-claude.md
---

# Claude

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/claude.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Claude: Pricing.

## Pricing

Claude Code reports total cache-write tokens in usage.cache_creation_input_tokens.
When available, it also splits those writes by duration in
usage.cache_creation.ephemeral_5m_input_tokens and
usage.cache_creation.ephemeral_1h_input_tokens. CodeBurn keeps the existing
aggregate cache-write token total for reports, but prices the 1-hour portion at
2x base input cost (1.6x the 5-minute cache-write rate exposed by LiteLLM).
If the split fields are missing, the parser falls back to the legacy behavior
and prices every cache write at the 5-minute rate.

For Desktop ledger records, CodeBurn uses the shared CodeBurn pricing table
and configured price overrides for known model ids. The recorded ledger cost
is used only as a fallback when CodeBurn has no billable price for that model,
so changing Claude Desktop pricing does not replace a CodeBurn estimate.
The raw model id remains available to pricing; route variants such as
us.anthropic.… and global.anthropic.… are not collapsed for billing.

## Bedrock sessions

The JSONL has no provider field; the only trace of how a call was billed is
the model id. With CLAUDE_CODE_USE_BEDROCK=1 the assistant messages record
Bedrock's id — anthropic.claude-haiku-4-5-20251001-v1:0, or with the
cross-region profile prefix the user configured, us.anthropic.… — where a
direct-API session records claude-haiku-4-5-20251001. getModelRoute reads
the shape, so the rows are Haiku 4.5, Haiku 4.5 (Bedrock) and
Haiku 4.5 (Bedrock us): three SKUs at three prices, kept apart on every
surface (see "Model rows and billing routes" in ../architecture.md). Vertex
ids (claude-…@20251001) are not a route yet; the @ suffix is stripped and
they merge with the direct row.

## Caching

None at the provider level. The daily aggregation cache (src/daily-cache.ts) reuses prior computed days.

## Quirks

- The parser is in src/parser.ts, not in src/providers/claude.ts. Anything that changes Claude parsing belongs in parser.ts.
- Streaming responses produce duplicate message IDs across resumed sessions; parser.ts strips them via the global seenMsgIds Set.
- Model display names are mapped in claude.ts:7-20; add new versions there when Anthropic releases them.

## Early quota resets

Anthropic sometimes resets a usage window before its scheduled time. The menubar
notices on the existing refresh lifecycle — no extra request — by comparing each
fetch's windows against the previous fetch's readings, which are kept per window
in UserDefaults alongside the record of what has already been announced.
Everything is local; nothing is fetched to produce it. A detected reset posts one
system notification and nothing else: there is no persistent UI for it.

The detection is deliberately quiet. It needs a validated window length (the
fixed 5-hour and 7-day limits), a stored reset that has not yet passed, and
either a reset time anchored to a genuinely new cycle or a fall of at least 40
points that lands at or under 10%. A scheduled reset, a plan change, clock or
timestamp skew, a window appearing or disappearing, a first observation and a
reconnect after a terminal failure all produce nothing.

## When fixing a bug here

1. Confirm whether the bug is in discovery (sessions not picked up) or parsing (sessions found but data wrong).
2. Discovery bugs live in claude.ts:78-99. Verify the directory layout you expect actually matches what Claude writes today.
3. Parsing bugs live in src/parser.ts. Look for parseSessionFile, groupIntoTurns, and dedupeStreamingMessageIds.
4. Add a fixture under tests/fixtures/ and a test under tests/parser-claude-cwd.test.ts (or a new file). Do not mock the filesystem.
