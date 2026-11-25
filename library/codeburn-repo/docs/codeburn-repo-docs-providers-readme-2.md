---
title: "Provider Docs: Lazy (loaded on first call)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Provider Docs: Lazy (loaded on first call)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-readme.md
---

# Provider Docs

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/README.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Provider Docs: Lazy (loaded on first call).

## Lazy (loaded on first call)

| Provider | Storage | Source | Test |
|---|---|---|---|
| [Antigravity](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity.md) | protobuf over RPC | src/providers/antigravity.ts | tests/providers/antigravity.test.ts |
| [Crush](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-crush.md) | SQLite (per-project) | src/providers/crush.ts | tests/providers/crush.test.ts |
| [Forge](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-forge.md) | SQLite | src/providers/forge.ts | tests/providers/forge.test.ts |
| [Cursor](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor.md) | SQLite | src/providers/cursor.ts | tests/providers/cursor.test.ts |
| [Cursor Agent](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-agent.md) | text / JSONL | src/providers/cursor-agent.ts | tests/providers/cursor-agent.test.ts |
| [Goose](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-goose.md) | SQLite | src/providers/goose.ts | none |
| [OpenCode](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-opencode.md) | SQLite | src/providers/opencode.ts | tests/providers/opencode.test.ts |
| [Warp](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-warp.md) | SQLite | src/providers/warp.ts | tests/providers/warp.test.ts |
| [Vercel AI Gateway](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-vercel-gateway.md) | REST API | src/providers/vercel-gateway.ts | tests/providers/vercel-gateway.test.ts |
| [ZCode](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-zcode.md) | SQLite (usage) + z.ai quota endpoint (plan) | src/providers/zcode.ts, src/quota/zcode.ts | tests/providers/zcode.test.ts, tests/quota-zcode.test.ts |
| [Zed](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-zed.md) | SQLite | src/providers/zed.ts | tests/providers/zed.test.ts |

## Shared

| Helper | Used by | Source |
|---|---|---|
| [vscode-cline-parser](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-vscode-cline-parser.md) | cline, ibm-bob, kilo-code | src/providers/vscode-cline-parser.ts |

## File Format

Each provider doc has the same structure:

1. One-line summary of what the provider integrates.
2. Where it reads from on disk (or over RPC).
3. Storage format and validation rules.
4. Caching (which cache layer, if any).
5. Deduplication key so you understand cross-provider dedup.
6. Quirks that have bitten us before.
7. When fixing a bug here as a checklist.

If you add a new provider, copy claude.md as a template and fill in your provider's specifics. Update this index, and prefer adding a real test fixture under tests/providers/.
