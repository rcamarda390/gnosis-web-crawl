---
title: "Desktop data lifecycle: Plans and Menu Bar capability contract"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/desktop-data-lifecycle.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Desktop data lifecycle: Plans and Menu Bar capability contract."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-design-desktop-data-lifecycle.md
---

# Desktop data lifecycle

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/design/desktop-data-lifecycle.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Desktop data lifecycle: Plans and Menu Bar capability contract.

## Plans and Menu Bar capability contract

Provider visibility is not provider capability. The icon/catalog work may know
dozens of agent brands; a live quota card is allowed only when a tested adapter
exists.

The currently implemented live quota set is six providers on both surfaces:
Claude, Codex, Gemini, Copilot, Antigravity and Kimi. Desktop and Menu Bar use
the same underlying CLI/local sources. For CodeBurn-owned Keychain caches:

- Codex Desktop already reads the native Menu Bar cache
  org.agentseal.codeburn.menubar.codex.oauth.v1 / default.
- Claude Desktop reads the native Menu Bar cache
  org.agentseal.codeburn.menubar.claude.oauth.v1 / default, then falls back
  to Claude Code's own credential store.
- Tokens never cross renderer IPC and are never included in durable snapshots.

The native app deliberately requires a user-initiated Connect before reading a
credential source that can raise a macOS Keychain prompt. Therefore "automatic
bidirectional authentication" is not a truthful claim yet: Desktop can consume
the native CodeBurn caches, while a first native import still requires that one
explicit consent action. Removing it requires a shared native credential broker
and a security/privacy decision; it must not be implemented by putting secrets
in process arguments, renderer storage or a new plaintext file.

## Architectural follow-up

This change fixes the user-visible lifecycle without replacing the aggregation
engine. The broader constraint remains: Electron orchestrates several expensive
report commands and stores their rendered results. The durable end-state is one
incremental local index with explicit coverage watermarks, followed by cheap
queries for period/provider/view slices. That work is justified when measurements
show background warming still consumes material CPU or a selected uncached query
misses the interaction budget; it is not required to preserve the snapshot UX.

## Acceptance gates

- Restart with a heavy corpus: selected last-known content paints without a
  skeleton and a fresh request runs behind it.
- Leave the app covered longer than one configured cadence: return to a snapshot
  no older than the cadence plus one request duration.
- First-run queue order is deterministic and background-priority; a click jumps
  ahead of queued work.
- Today and Month never reuse a prior calendar-boundary snapshot.
- Every major destination has a warm snapshot after the background pass.
- Genuine progressive and stale-source payloads show different, accurate copy.
- No credential or bearer token appears in renderer storage or logs.
- Claude and Codex native Keychain cache reads are exact-service, read-only and
  covered by malformed/access-denied/fallback tests.
