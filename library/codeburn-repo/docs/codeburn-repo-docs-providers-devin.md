---
title: "Devin"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/devin.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Devin."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin-2.md
---

# Devin

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/devin.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Devin.

Cognition Devin CLI local usage tracking.

- Source: src/providers/devin.ts
- Loading: eager (src/providers/index.ts)
- Test: tests/providers/devin.test.ts, tests/providers/devin-sessions-db.test.ts

## Where it reads from

Devin CLI data lives under:

```text
~/.local/share/devin/cli/
```

The usage source is the CLI's SQLite store, opened read-only:

```text
~/.local/share/devin/cli/sessions.db
```

Transcript JSON is an export-only snapshot of a subset of that store:

```text
~/.local/share/devin/cli/transcripts/*.json
```

When sessions.db opens and has a message_nodes table, transcripts are not
read at all, so the two never double count. Transcripts are parsed only when the
database is missing or unusable (no SQLite, older build without
message_nodes); sessions.db then still enriches them when it can.

## sessions.db usage

One source per non-hidden session: <sessions.db path>:<session id>. The
parser reads message_nodes for that session in node_id keyset batches and
pulls only the JSON fields it needs, so tool output never reaches JS.

Each assistant node's chat_message.metadata supplies request_id,
generation_model, created_at (the call time; the row's created_at is not)
and metrics. metrics.input_tokens already excludes cache reads, so nothing
is carved out. cache_read_tokens and cache_creation_tokens may be null.

Devin stores each retry of a request as a sibling node with the same
request_id and identical metrics, so the request id is the dedup key. Nodes
off sessions.main_chain_id are distinct requests and count. compactor and
cache_keepalive requests are real calls and count too.

Tools come from chat_message.tool_calls[].name. The task text is the nearest
ancestor user node with metadata.is_user_input = true (a cache_keepalive
"continue" is not one), then sessions.title, then the first prompt_history
row. A locked database (SQLITE_BUSY) is rethrown so the refresh retries
instead of reading the store as empty.

## Configuration

None. Devin is priced from per-step tokens like every other provider, so it
needs no config to appear in CLI/UI results.

## Storage format

Transcript root is a JSON object following the [ATIF-v1.7 trajectory schema][atif],
with Devin-specific additions such as per-step metadata and extra. The
parser does not validate schema_version; it only requires a parseable object
with steps[].

Core fields include session_id, agent.model_name, agent.extra (Devin
backend/permission info), final_metrics, and steps[].

Steps now support two metric sources. The parser checks step.metrics first
(the standard ATIF location) and falls back to step.metadata.metrics (the
legacy Devin location). committed_acu_cost is ignored wherever it appears.

Messages can be a plain string or an array of ContentPart objects (text or
image), following the ATIF v1.6+ multimodal content model. The parser
normalises both forms when extracting user messages.

Each counted step can provide:

- step_id
- metrics.prompt_tokens (or metadata.metrics.input_tokens)
- metrics.completion_tokens (or metadata.metrics.output_tokens)
- metrics.extra.cache_creation_input_tokens (or metadata.metrics.cache_creation_tokens)
- metrics.cached_tokens (or metadata.metrics.cache_read_tokens)
- metadata.created_at
- metadata.generation_model (or extra.generation_model)
- metadata.request_id
- tool_calls[].function_name
- observation.results[] (tool output; not parsed for usage)

User steps (source === "user" or metadata.is_user_input === true) are skipped. Non-user
steps are included only if they have positive token usage.
