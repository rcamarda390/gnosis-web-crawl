---
title: "Changelog: Added"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-41.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-43.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added.

## Added

- The CLI now computes the anonymous usage aggregate the desktop app and the Windows tray send, so both report the identical shape. codeburn status --format menubar-json gains a telemetrySnapshot block (schema 2) built by src/telemetry-snapshot.ts from the payload and its own turn-level reports. Its headline signal is the model x task cross: up to 8 models, each with a cost bucket, a turn bucket, a one-shot rate and up to 6 task categories with their share of that model's turns, alongside up to 12 task categories with their top models, providers, MCP servers, skills, tools, a session count and median-length bucket, and cache-hit and retry-tax shares. Every magnitude is a bucket label, never an exact dollar amount, count or duration, and every name is a model or configuration identifier: nothing in the block is derived from a working directory, project name, branch name, file path or message text. The desktop app sends the block verbatim as the once-daily usage_snapshot event when the CLI provides it and falls back to its own renderer-side builder for an older CLI, and it adds five name-only interaction events (optimize_apply, plan_set, export, compare_view, settings_change). Telemetry is off by default in the EU/EEA/UK/CH and when the region is unknown, on by default elsewhere (the first-run consent screen is not shown in this version; onboarding completes with that regional default), and switchable at any time in Settings > Privacy & data; README documents exactly what each event carries. STATUS_SNAPSHOT_VERSION moves to 4 so persisted status snapshots re-derive with the new field.

## Added (cont. 1)

- Bundled pricing is refreshed for this release. The primary LiteLLM snapshot moves from 4669 to 4739 models: 71 added, 1 removed (azure_ai/deepseek-v4-flash-0731, re-added under LiteLLM's new casing) and 18 repriced. The fallback table moves from 200 to 203 rows: 4 added (claude-fable-5.1:batch, gemini-3.8-flash:batch, glm-flash-latest), 1 removed and 4 repriced. Among models CodeBurn users actually run, kimi-k2.5, kimi-k2.6 and their Azure rows plus azure_ai/deepseek-v4-flash and azure_ai/deepseek-v4-pro gain a cache-write price; deepseek-v4-flash-0731 moves to $0.20 input and $0.40 output per million; mistral-medium, magistral-medium-latest and magistral-small-latest are repriced with a cache-write rate added; Qwen/Qwen3.8-2.4T-A95B drops to $2.00 input and $6.00 output per million with its cache-write rate halved; and gpt-realtime-2 output rises from $16 to $24 per million. New rows of note are gemini-3.8-flash, grok-build-latest, gpt-6-astra, glm-5p3-flash, azure_ai/kimi-k2.7-code and the us-gov Bedrock Claude Opus 4.8 and Sonnet 5 rows. (#1254)
- codeburn quota prints live capacity for every coding tool you are signed in to on this machine. The new command lists each provider's quota windows as a table, or as machine-readable output with --format json. Ten adapters ship with it: Antigravity, Claude, ClinePass, Codex, Copilot, Cursor, Gemini, Grok, Kimi and Z.ai. It landed together with the Windows Capacity Dock, which is its first consumer. (#1228)

## Added (cont. 2)

- A provider that records tokens but no dollar cost stays visible in the agent tabs. The tabs filtered strictly on cost > 0, so Hermes on a flat subscription, free-tier models and any unpriced model vanished from the strip even though their usage existed. The menubar payload now carries a per-provider activity signal and the tab strip keys visibility off that instead: a provider with real usage stays listed at $0 recorded cost, while a provider merely discovered on disk stays hidden. The same rule is applied across the macOS menubar, the Electron renderer and the Windows payload, and an older payload without the signal keeps the previous detected-provider behaviour. (#1214) Thanks @MiguelMachado-dev.
