---
title: "Devin: Pricing"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/devin.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Devin: Pricing."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin-3.md
---

# Devin

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/devin.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Devin: Pricing.

## Pricing

Per step, from tokens and the model id, through calculateCost() — the same
pricing tables every other provider uses. The pricing id is
metadata.generation_model (or extra.generation_model), falling back to
step.model_name, agent.model_name, then sessions.model; a MODEL_*
placeholder is never used for pricing. gpt-5-3-codex style ids are rewritten
to gpt-5.3-codex before lookup, so they hit their own row instead of
collapsing to the base gpt-5 price.

Transcript metrics.prompt_tokens is OpenAI-style, with the cached tokens
counted inside it, so the cached share is subtracted from input rather than
billed twice. Devin's own metadata.metrics.input_tokens (in sessions.db and
legacy transcripts) excludes cache reads and is used as is.

A model with no pricing row (today: swe-2-high, swe-2-max, swe-2-medium,
compactor) costs $0 and warns once,
like any other unpriced model. It is never silently priced off a neighbouring
row.

src/parser.ts preserves Devin's provider-supplied costUSD instead of
re-pricing it, because the call carries Devin's display model name.

## sessions.db session columns

The provider reads these columns from sessions:

| Column              | Use                                                                                                         |
| ------------------- | ----------------------------------------------------------------------------------------------------------- |
| id                | source key; for transcripts, joined with session_id (discovery uses the filename before .json)          |
| working_directory | projectPath and derived project name                                                                      |
| model             | model fallback                                                                                              |
| title             | task text; project name fallback (falls back to the session's first prompt_history row when empty)         |
| created_at        | timestamp fallback                                                                                          |
| last_activity_at  | preferred session timestamp fallback                                                                        |
| hidden            | skip hidden sessions                                                                                        |

prompt_history supplies the task text for a session Devin has not titled yet.
tool_call_state is not parsed.

## Timestamps

Step timestamps come from metadata.created_at, falling back to
sessions.last_activity_at, then sessions.created_at.

Transcript step timestamps are passed through as ATIF string timestamps.
Numeric normalization is only applied to sessions.db timestamps:

- less than 10_000_000_000: seconds
- otherwise: milliseconds

## Model Resolution

Model names (display and pricing) resolve in this order:

1. step.metadata.generation_model
2. step.model_name
3. transcript.agent.model_name
4. sessions.model
5. devin

## Caching

No provider-level cache.

A sessions.db source is fingerprinted with its -wal sibling, so any write
to the store reparses every session (about a second for 85 sessions). A
transcript source is always reparsed by src/parser.ts, because sessions.db
can change without the transcript JSON fingerprint changing.

## Deduplication

devin:<sessionId>:<request_id> for sessions.db (node-<node_id> when a
node has no request id), devin:<sessionId>:<step.step_id> for transcripts.

The provider name is part of the key via the devin: prefix.
