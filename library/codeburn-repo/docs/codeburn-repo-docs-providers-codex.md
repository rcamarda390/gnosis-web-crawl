---
title: "Codex"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Codex."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codex-2.md
---

# Codex

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/codex.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Codex.

OpenAI Codex CLI.

- Source: src/providers/codex.ts
- Loading: eager (src/providers/index.ts:2)
- Test: tests/providers/codex.test.ts (1075 lines)

## Where it reads from

$CODEX_HOME if set, otherwise ~/.codex. Active sessions are nested by date:

```
~/.codex/sessions/<YYYY>/<MM>/<DD>/rollout-*.jsonl
```

Archived sessions are stored in a flat directory and are included in usage reports:

```
~/.codex/archived_sessions/rollout-*.jsonl
```

The active-session discovery walk uses strict regex (^\d{4}$, ^\d{2}$) on each path component.

Reports also read the optional session_index.jsonl in each discovered Codex
home (CODEX_HOME, launcher/billed homes and supported WSL homes). The newest
valid thread_name for a session id supplies its display title, including
archived sessions. updated_at orders names; ties and undated records use the
last valid line. Names use the existing 200-character display bound and control
character sanitization. Missing, unreadable, malformed or blank entries keep the
existing title/ID fallback. Non-files and indexes over 64 MiB are ignored.

Names are overlaid when returning a report, so renames appear even on memory or
disk usage-cache hits. The index and cached usage are never rewritten by this
lookup; session IDs, token counts and costs remain unchanged.

## Storage format

JSONL. Validation of the first line is structural: it must parse as JSON, have type === "session_meta", and carry a payload that is a plain object (not missing, not a scalar, not an array). Files that fail this check are silently skipped.

payload.originator is deliberately not part of the check. It is a free-form client identity string, not a format marker: Codex CLI writes codex-tui / codex_exec / codex_cli_rs, Codex Desktop writes Codex Desktop, and third-party frontends driving codex app-server write their own values (t3code_desktop, JetBrains.IntelliJ IDEA, ...) into structurally identical rollouts. Gating discovery on the spelling silently dropped those sessions from every report and required a new allowlist entry per client (issues #626, #873). Directory ownership decides the provider instead: codex.ts is the only provider that reads ~/.codex, and the walk only visits rollout-*.jsonl under the strict YYYY/MM/DD path or archived_sessions/. originator is still parsed into the session meta entry, but nothing downstream reads it.

Because admission no longer implies a known client, every payload field is treated as untrusted JSON. payload.cwd in particular is type-guarded before it reaches sanitizeProject (discovery) or projectPath/workingDirectory (parse): a non-string cwd falls back to the unknown project instead of throwing out of discoverSessions, which safeDiscoverSessions would have turned into an empty session list for the *entire* provider.

The first line read is capped at 1 MB (FIRST_LINE_READ_CAP). Codex CLI 0.128+ embeds the full system prompt in session_meta, which can run 20-27 KB; the cap leaves headroom while bounding memory if a corrupt file has no newline.

## Caching

src/codex-cache.ts writes ~/.cache/codeburn/codex-results.v<n>.json (or $CODEBURN_CACHE_DIR/codex-results.v<n>.json). The unsuffixed codex-results.json is left for older binaries; a matching-version copy is adopted once and never overwritten. Each entry is keyed by absolute file path and validated against mtimeMs + sizeBytes. Cached entries are returned wholesale.

A session that yielded zero parseable lines does not write to the cache (codex.ts:419); this prevents a transient read failure from pinning an empty result against a fingerprint.
