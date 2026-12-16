---
title: "Crystals and replay"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/crystals-and-replay.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Crystals and replay."
relates_to:
---

# Crystals and replay

> Source: https://www.agent-memory.dev/docs/crystals-and-replay.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Crystals and replay.

> Compress finished work, import transcripts, replay sessions

## Crystallize

memory\_crystallize (POST /agentmemory/crystals/create) takes a list of completed action IDs and asks the LLM to compress the chain into a crystal: a narrative, key outcomes, files affected, and lessons. Every action must be done or cancelled; anything still in flight is rejected. Requires a provider key.
POST /agentmemory/crystals/auto sweeps done actions past a cutoff that are not yet crystallized, groups them by parent action or project, and crystallizes each group. dryRun: true returns the groups without writing. GET /agentmemory/crystals lists crystals by project or session.
The same sweep runs without a request after a session ends, when consolidation is on and an LLM provider is chosen. It runs at most once in each AGENTMEMORY\_CONSOLIDATION\_COOLDOWN\_MS window (default 5 minutes). It reads done actions only. If your agents do not create and complete [actions](by-subject/agentmemory-site/docs/agentmemory-site-docs-actions.md), no crystals are made.

## Import JSONL transcripts

```bash theme={"dark"}
npx @agentmemory/agentmemory import-jsonl
```
Run this with the daemon running. It scans ~/.claude/projects (or a path you pass) for Claude Code JSONL transcripts and imports them as sessions with observations. Import can also derive crystals and lessons. Lessons are extracted as whole sentences (ignoring trigger words inside identifiers, wiki links, and code), re-importing the same session does not reinforce its lessons, and re-importing a transcript without sessionId merges into its earlier session instead of adding a copy. The same operation is POST /agentmemory/replay/import-jsonl. Imported sessions appear in Replay and are searchable through normal recall. For larger trees, use --max-files  or import one subdirectory at a time. To clean up broken fragment lessons pinned by older imports, run memory\_diagnose and memory\_heal with categories: ["lessons"] (dryRun: true to preview).
| Guard | Behavior |
| - | - |
| --max-files | Scan cap, default 200, hard upper bound 1000; out-of-range requests are rejected at the HTTP layer |
| Symlinks | Refused |
| Sensitive-looking paths | Refused |
| Path confinement | Only the data dir, ~/.agentmemory, a directory listed in AGENTMEMORY\_IMPORT\_ROOT, or the default ~/.claude/projects are accepted; everything else is refused |
| Imported records | Stamped with origin channel import and indexed for recall; vectors require an embedding provider |

## Replay

GET /agentmemory/replay/sessions lists imported sessions; GET /agentmemory/replay/load returns one for playback. The viewer's Replay tab plays these transcripts as a timeline, and the Timeline tab defaults to the session with the most observations.
