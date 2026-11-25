---
title: "Kiro"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/kiro.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Kiro."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-kiro-2.md
---

# Kiro

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/kiro.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Kiro.

Kiro IDE chat history.

- Source: src/providers/kiro.ts
- Loading: eager (src/providers/index.ts:7)
- Test: tests/providers/kiro.test.ts

## Where it reads from

VS Code-style globalStorage at kiro.kiroagent:

| Platform | Path |
|---|---|
| macOS | ~/Library/Application Support/Kiro/User/globalStorage/kiro.kiroagent |
| Windows | %APPDATA%/Kiro/User/globalStorage/kiro.kiroagent |
| Linux | ~/.config/Kiro/User/globalStorage/kiro.kiroagent and ~/.kiro-server/data/User/globalStorage/kiro.kiroagent (remote dev boxes / Cloud Desktop) |

On Linux both the local and remote-server globalStorage paths are scanned when present.

Two more stores live outside globalStorage, under ~/.kiro/sessions (honors KIRO_HOME):

- CLI store: ~/.kiro/sessions/cli/<id>.jsonl (+ companion <id>.json)
- IDE v2 store: ~/.kiro/sessions/<workspace-hash>/sess_<id>/ (see below)

Sessions in globalStorage are under hash-named workspace subdirectories. Discovery keeps backward compatibility with legacy .chat files and also scans the post-February 2026 extensionless format:

- <workspace-hash>/<execution-id>.chat legacy session files
- <workspace-hash>/<session-hash> extensionless session index files
- <workspace-hash>/<session-hash>/<execution-hash> extensionless execution files inside session directories
- workspace-sessions/<base64url(path)>/<uuid>.json v1 session records, a sibling of the workspace-hash directories at the kiro.kiroagent root (conversation spine; execution-backed stubs are skipped to avoid double-counting the execution files)

## Storage format

Kiro has several known formats across generations:

- Legacy .chat files with { chat, metadata, executionId }
- Modern extensionless execution files with identifiers/timestamps at the top level plus conversation fields such as messages, conversation, chat, transcript, entries, events, context.messages, or direct prompt/response fields. In v1 these are the *content* half; the paired workspace-sessions/<uuid>.json record is the *spine* (linked by executionId ⇄ chatSessionId).
- CLI JSONL: one { version, kind, data } event per line + a companion <id>.json with session_state metering (metering_usage gives real per-turn cost in credits).
- IDE v2 (sess_<id>/): a self-contained, event-sourced session directory — session.json (metadata incl. the real modelId, title, workspacePaths) + messages.jsonl (append-only { id, timestamp, payload:{ type, ... } } events) + publish.cursor + snapshots/. Assistant content is inline (no separate execution files). Usage is billed in credits via usage_summary.promptTurnSummaries (no token counts): cost comes from credits at the public overage rate ($0.04/credit, USD_PER_KIRO_CREDIT), while token counts are estimated from transcript text.

Session index files with { executions: [...] } are discovered but skipped during parsing because they do not contain conversation content.

## Caching

None.

## Deduplication

Modern files deduplicate per session/execution pair. Legacy .chat files deduplicate per workflow/execution pair. CLI turns key on kiro-cli:<sessionId>:<turnIndex>. v2 turns key on kiro-v2:<sessionId>:<executionId>.

The stores are disjoint (v2 sessions use sess_-prefixed IDs in a separate directory), so no session is counted twice today. Migration from v1 workspace-sessions to v2 is currently detect-only; if it begins moving records, add a guard preferring v2 when the same logical session appears in both.
