---
title: "DeepSeek Harness (dsh): When fixing a bug here"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/dsh.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use DeepSeek Harness (dsh): When fixing a bug here."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh-2.md
---

# DeepSeek Harness (dsh)

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/dsh.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use DeepSeek Harness (dsh): When fixing a bug here.

## When fixing a bug here

v3-retry.jsonl also covers a failed assistant/attempt, scheduled retry, and successful settlement with exact totalTokens. The same official strict restore and reducer yield input 110, output 24, cache read 33, and cache write 7 (174 total tokens); v4-retry.jsonl is the v4-stamped equivalent.

1. Reproduce with a minimal session dir: sessions/--proj--/<id>/session.jsonl (uncompressed is easiest to hand-write).
2. tests/fixtures/dsh/bash-tool-turn.jsonl is the upstream examples/acp-agent/tests/snapshots/bash-tool-turn/session.jsonl snapshot with its template placeholders filled in — refresh it from the DSH repo when the format moves.
3. Run tests/providers/dsh.test.ts.
4. .zstd fixtures must compress each batch separately; one zstdCompressSync over the whole file is a single-frame layout DSH never writes.
5. tests/fixtures/dsh/v0.jsonl through v3.jsonl are minimal synthetic, sanitized format fixtures. Each was restored with DSH's official sessionFormatCatalog (recovery: 'strict', validation: 'current') and folded through tokenUsageProjectionDefinition at DSH commit c291e7961a515f6d7af9304e7fd1d257929aef26. All four yield uncached input 100, full output 20, cache read 30, and cache write 5; the provider tests assert those buckets, including inclusive output and informational reasoning detail. v0/v1 cite their top-level chunk via sourceEventSeqs; v2/v3 carry the embedded stream. v4.jsonl and v4-retry.jsonl are the v4 companions, restored with @deepseek-ai/dsh-session-format-catalog@0.2.0-rc.2 (same strict/current policy) and carrying the same buckets plus the informational totalTokens field every v4 usage records.
