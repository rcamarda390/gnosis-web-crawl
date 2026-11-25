---
title: "Provider Docs"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Provider Docs."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-readme-2.md
---

# Provider Docs

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/README.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Provider Docs.

One file per provider integration. If you are fixing a bug or adding a feature scoped to a single provider, read the file for that provider first; it tells you which file to edit, where on disk the source data lives, and what edge cases the test suite already covers.

For the architectural picture, see ../architecture.md.

## Eager (always loaded)

| Provider | Storage | Source | Test |
|---|---|---|---|
| [Amp](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-amp.md) | JSON (per-thread) | src/providers/amp.ts | tests/providers/amp.test.ts |
| [Claude](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-claude.md) | JSONL (no parser) | src/providers/claude.ts | none (covered indirectly) |
| [Cline](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cline.md) | JSON | src/providers/cline.ts | tests/providers/cline.test.ts |
| [Cline CLI](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cline-cli.md) | JSON | src/providers/cline-cli.ts | tests/providers/cline-cli.test.ts |
| [CodeWhale](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codewhale.md) | JSON | src/providers/codewhale.ts | tests/providers/codewhale.test.ts |
| [Command Code](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-command-code.md) | JSONL | src/providers/command-code.ts | tests/providers/command-code.test.ts |
| [Codebuff](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codebuff.md) | JSON | src/providers/codebuff.ts | tests/providers/codebuff.test.ts |
| [Codex](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex.md) | JSONL | src/providers/codex.ts | tests/providers/codex.test.ts |
| [Copilot](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-copilot.md) | JSONL + SQLite (OTel) + Nitrite .db (JetBrains) | src/providers/copilot.ts | tests/providers/copilot.test.ts |
| [Devin](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin.md) | JSON + SQLite enrichment | src/providers/devin.ts | tests/providers/devin.test.ts |
| [Droid](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-droid.md) | JSONL | src/providers/droid.ts | tests/providers/droid.test.ts |
| [DeepSeek Harness](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh.md) | JSONL (zstd frames) | src/providers/dsh.ts | tests/providers/dsh.test.ts |
| [Gemini](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-gemini.md) | JSON / JSONL | src/providers/gemini.ts | tests/providers/gemini.test.ts |
| [Hermes Agent](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-hermes.md) | SQLite | src/providers/hermes.ts | tests/providers/hermes.test.ts |
| [IBM Bob](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-ibm-bob.md) | JSON | src/providers/ibm-bob.ts | tests/providers/ibm-bob.test.ts |
| [KiloCode](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kilo-code.md) | JSON | src/providers/kilo-code.ts | tests/providers/kilo-code.test.ts |
| [Kiro](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kiro.md) | JSON | src/providers/kiro.ts | tests/providers/kiro.test.ts |
| [Kimi](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kimi.md) | JSONL | src/providers/kimi.ts | tests/providers/kimi.test.ts |
| [Kimi Code](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kimicode.md) | JSONL | src/providers/kimicode.ts | tests/providers/kimicode.test.ts |

## Eager (always loaded) (cont. 1)

| Provider | Storage | Source | Test |
|---|---|---|---|
| [LingTai TUI](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-lingtai-tui.md) | JSONL | src/providers/lingtai-tui.ts | tests/providers/lingtai-tui.test.ts |
| [Mistral Vibe](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-mistral-vibe.md) | JSON / JSONL | src/providers/mistral-vibe.ts | tests/providers/mistral-vibe.test.ts |
| [Mux](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-mux.md) | JSONL | src/providers/mux.ts | tests/providers/mux.test.ts |
| [OpenClaw](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-openclaw.md) | JSONL | src/providers/openclaw.ts | tests/providers/openclaw.test.ts |
| [OpenClaude](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-openclaude.md) | JSONL | src/providers/openclaude.ts | tests/providers/openclaude.test.ts |
| [Open Design](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-open-design.md) | JSONL | src/providers/open-design.ts | tests/providers/open-design.test.ts |
| [Pi](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-pi.md) | JSONL | src/providers/pi.ts | tests/providers/pi.test.ts |
| [OMP](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-omp.md) | JSONL | src/providers/pi.ts | tests/providers/omp.test.ts |
| [Qwen](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-qwen.md) | JSONL | src/providers/qwen.ts | none |
| [Quick Desktop](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-quickdesk.md) | EMF JSONL + SQLite | src/providers/quickdesk.ts | tests/providers/quickdesk.test.ts |
| [Zerostack](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-zerostack.md) | JSON | src/providers/zerostack.ts | tests/providers/zerostack.test.ts |
| [Grok Build](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grok.md) | JSON/JSONL | src/providers/grok.ts | tests/providers/grok.test.ts |
| [Grok Bot](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot.md) | JSON | src/providers/grokbot.ts | tests/providers/grokbot.test.ts |
