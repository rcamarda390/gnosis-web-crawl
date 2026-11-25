---
title: "DeepSeek Harness (dsh)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/dsh.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use DeepSeek Harness (dsh)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh-2.md
---

# DeepSeek Harness (dsh)

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/dsh.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use DeepSeek Harness (dsh).

DeepSeek's open-source agent harness (dsh, npm @deepseek-ai/dsh). Unrelated to the [CodeWhale](by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-codewhale.md) provider, which reads the DeepSeek desktop app.

- Source: src/providers/dsh.ts
- Loading: eager (src/providers/index.ts)
- Test: tests/providers/dsh.test.ts

## Where it reads from

| Level | Env var | Default |
|---|---|---|
| sessions | — | <root>/sessions |
| root | DSH_HOME | ~/.dsh |

An empty DSH_HOME is treated as unset. probeRoots() reports the resolved sessions dir, so codeburn doctor distinguishes "dsh not installed" from "DSH_HOME pointing somewhere empty". When discovery skips unknown highest generations, doctor reports skippedVersionCount in JSON and the skipped session count in its error verdict. Warnings are emitted once per unknown version, while every excluded session contributes to the count.

## Storage format

```
sessions/--<slugified-cwd>--/<session-id>/
  session.jsonl[.zstd]       format v0
  session.v1.jsonl[.zstd]    format v1
  session.v2.jsonl[.zstd]    format v2
  session.v3.jsonl[.zstd]    format v3
  session.v4.jsonl[.zstd]    format v4
```

Separate sessions are all counted, including sessions with only legacy v0/v1
logs alongside sessions using v2/v3/v4. Generation selection applies only within
one session directory; a newer-format session never supersedes another session.

Both compression variants are read. Migrated generations are immutable and may
coexist; CodeBurn selects the numerically highest canonical generation per
Session. If that generation is unknown, corrupt, or disagrees with its header,
the Session is skipped with a notice instead of silently falling back to an
older snapshot. The log is append-only JSONL whose first line is the session header:

```jsonc
{ "type": "session", "version": 0, "id": "...", "createdAt": 1783352050748,
  "cwd": "/home/u/proj", "parentSession": "...", "seedLength": 3, "delegationDepth": 0 }
```

cwd becomes projectPath / workingDirectory (git-repo attribution) and its last segment the project name.

Every later line is one event { type, seq, time, data }. Formats v0/v1 keep
stream chunks as top-level events (with delta runs packed into storage rows).
Formats v2/v3/v4 embed the compact stream in each assistant/message or
assistant/attempt. The parser reads:

## Storage format (cont. 1)

| Event | Used for |
|---|---|
| turn/start | current turn number |
| user/message | the turn's preview, when data.source.kind === 'user' |
| request/header | data.header.config.model — the model for steps that follow |
| assistant/chunk with chunk.type === 'usage' | v0/v1 streamed usage sample for (turn, step) |
| assistant/message | successful attempt; top-level usage wins, then embedded stream usage; plus data.message.source.model |
| assistant/attempt | failed/retried attempt usage from its embedded stream |
| llm/retry-started | closes the replacement slot so the next settlement is an additional billed attempt |
| request/context | actual route/model fallback for attempts without a successful message |
| tool/call | tool names, bash commands, skill names |

One parsed call per model attempt. The first attempt keeps dedup key
dsh:<sessionId>:<turn>:<step>; retries add :attempt:<n>.

.zstd logs are a concatenation of independent zstd frames, one per write batch, so they are decoded frame by frame behind a structural frame scan ported from @deepseek-ai/dsh-session-persistence-jsonl. Decoded with the built-in zlib.zstdDecompressSync (Node 22.15+, the CLI floor).

## Caching

None at the provider level; the log file is the cached source path and the normal parser/cache layers apply. Cache invalidates on DSH_HOME (PROVIDER_ENV_VARS) and on parser changes (PROVIDER_PARSE_VERSIONS).
