---
title: "Grok Build: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grok.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Grok Build: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grok.md
---

# Grok Build

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grok.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Grok Build: Quirks.

## Quirks

- Two token paths. Completed turns carry provider usage; sessions from older CLI versions have only the context curve and therefore remain estimates (likely an upper bound, since re-sent context is cached server-side and not exposed in those files).
- A turn with no turn_completed record is dropped inside an otherwise-covered session (see Token model). The session still reports, marked estimated, but reads low by those turns.
- No bash-command capture. Tool names come from signals.toolsUsed; per-command bash text is not extracted, so bashCommands is empty.
- Whole-session timestamp. Spend is attributed to updated_at, since the context curve is cumulative.
- Subscription vs API. Grok Build runs via either a metered xAI API account (tiered) or a SuperGrok subscription; the session files do not record which.

## When fixing a bug here

1. Discovery: check the sessions/<cwd>/<uuid>/ walk and the GROK_HOME resolution.
2. Token accounting: see parseUpdates (deduplicates turn_completed by snake_case prompt_id, then falls back to grouping streamed chunks by camelCase _meta.promptId).
3. Add a fixture-format session under tests/providers/grok.test.ts; do not mock the filesystem.
