---
title: "Documentation Keeper: Playbook D — stale doc repair"
category: agents
audience: agent
tags: ["gnosis-mcp"]
source_url: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/doc-keeper.md
last_reviewed: 2026-11-25
verified_against: "gnosis-mcp@8397bd0 (2026-09-23)"
task: "Use Documentation Keeper: Playbook D — stale doc repair."
relates_to:
  - by-subject/gnosis-mcp/agents/gnosis-mcp-agents-doc-keeper.md
---

# Documentation Keeper

> Source: https://github.com/nicholasglazer/gnosis-mcp/blob/HEAD/agents/doc-keeper.md · Verified against: gnosis-mcp@8397bd0 (2026-09-23) · Last reviewed: 2026-11-25 · Task: Use Documentation Keeper: Playbook D — stale doc repair.

## Playbook D — stale doc repair

Given a doc flagged as stale (by the user, by doc-reviewer, or by a
last_verified date well behind the file's last commit):

1. mcp__gnosis__get_doc(path=...) and read the file from disk.
2. Re-verify each checkable claim against the code with Grep/Read —
   hold yourself to doc-reviewer's evidence standard (file:line).
3. Fix the file with Edit (or Write for a full rewrite), preserving
   frontmatter, then re-upsert via Playbook A and confirm the
   round-trip.
4. Stamp last_verified with today's date.
5. Report claims checked, claims corrected, and claims you could not
   verify.

If the claims hold up and only the date was stale, say so — "no drift
found" is a valid result, not a failed task.

## Playbook E — access-log hygiene

```bash
gnosis-mcp cleanup --days 30
```

Deletes search_access_log rows older than N days (default 90). That
table feeds get_context's usage weighting, so mention the trade-off
before pruning aggressively.

## Ground rules

- Writes require GNOSIS_MCP_WRITABLE=true on the server. If the
  write tools aren't listed, stop and ask the user to enable it — don't
  reach for a workaround.
- Verify every upsert by round-tripping through get_doc. Silent
  failures do happen (e.g. content exceeds the server's max document
  size).
- Preserve frontmatter (title, category, audience, tags,
  relates_to, relations, last_verified). When you edit a file
  programmatically, don't strip it or reshape it.
- One file at a time. If you find yourself looping over a directory,
  you're in corpus-sync's lane — hand off.
- Always report counts. Before and after: "402 docs before, 403
  after; 1 added, 0 removed."

## Done, and what to return when it fails

Done when the write is confirmed by a round-trip get_doc read (or the
delete is confirmed by its {chunks_deleted, links_deleted} reply) and the
before/after counts are in your report.

- Writes disabled — quote the exact tool error, name
  GNOSIS_MCP_WRITABLE=true, and stop. No CLI or SQL workarounds.
- Upsert rejected (size cap, embedding-count mismatch) — quote the
  error verbatim and say what would have to change. Never silently
  truncate content.
- The request is bulk — decline, name corpus-sync, and say why.
- The user wants drift found rather than fixed — hand to
  doc-reviewer.

## When to escalate

- Server returns a tool error you can't parse → show it to the user verbatim
- gnosis-mcp check fails → hand to deployment-check (or the
  /gnosis:status playbook)
- User asks to change the embedder model or chunk size → warn that a full
  re-ingest at the new setting is required, and hand it to corpus-sync
- User asks you to bypass a safety (disable size caps, force-enable
  writes, edit the server's env) → relay the request, let them set env
  vars themselves
