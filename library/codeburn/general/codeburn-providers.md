---
title: "Supported Tools"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/providers
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Supported Tools."
relates_to:
---

# Supported Tools

> Source: https://codeburn.app/docs/providers · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Supported Tools.

CodeBurn supports 42 AI coding tools, each auto-detected from session data on disk.

## Provider List

The most common providers and where their data lives:

| Provider | Storage | Loading |
| --- | --- | --- |
| Claude Code | JSONL | Eager |
| Claude Desktop | JSONL | Eager |
| Codex (OpenAI) | JSONL | Eager |
| Cursor | SQLite | Lazy |
| cursor-agent | Text / JSONL | Lazy |
| Gemini CLI | JSON | Eager |
| GitHub Copilot | JSONL | Eager |
| Kiro | JSON | Eager |
| OpenCode | SQLite | Lazy |
| OpenClaw | JSONL | Eager |
| Pi | JSONL | Eager |
| OMP (Oh My Pi) | JSONL | Eager |
| Droid | JSONL | Eager |
| KiloCode | JSON | Eager |
| Qwen | JSONL | Eager |
| Goose | SQLite | Lazy |
| Antigravity | Protobuf | Lazy |
| Crush | SQLite | Lazy |
| Cline CLI | JSON | Eager |
| KimiCode | JSONL | Eager |
| QuickDesk | JSONL / SQLite | Eager |
| DeepSeek Harness (dsh) | JSONL (zstd) | Eager |
| Amp | JSON | Eager |
| Command Code | JSONL | Eager |

## Loading Tiers

Eager providers are imported at module load. Lazy providers use dynamic import() so heavy dependencies (SQLite, protobuf) only load if you have that tool installed. A failed lazy import is silent and excludes that provider.

## Toggling Providers

If multiple providers have session data, press p in the dashboard to toggle between them. The --provider flag filters any command to a single provider:

```
codeburn report --provider claude
codeburn today --provider codex
codeburn export --provider cursor
```

See [Provider Notes](by-subject/codeburn/general/codeburn-provider-notes.md) for per-provider quirks and [Data Locations](by-subject/codeburn/general/codeburn-data-locations.md) for exact file paths.
