---
title: "DeepSeek Harness (dsh): Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/dsh.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use DeepSeek Harness (dsh): Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-dsh-3.md
---

# DeepSeek Harness (dsh)

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/dsh.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use DeepSeek Harness (dsh): Quirks.

## Quirks

- DSH is a developer preview. The parser explicitly supports released formats v0-v4 and checks both the canonical generation filename and header. A future version is skipped with a notice; a version bump upstream still requires a semantic reader update, not just relaxing the check. v4 (written by @deepseek-ai/dsh 0.2.0-rc.2) was admitted after verifying against DSH's official sessionFormatCatalog (recovery: 'strict', validation: 'current', @deepseek-ai/dsh-session-format-catalog@0.2.0-rc.2) that the parser's whole consumption surface is unchanged: dense seq, usage at assistant/message's data.usage (which gains an informational totalTokens sum) or its embedded stream, the tagged end-seed inheritance rule, and llm/retry-started attempt slots. What v4 changes — tool-result messages lifted to role tool, unknown content tags namespaced plugin:<name>, surface surfaceOp append/replace metadata, new header fields (agentPreset, origin), and untagged session/end-seed markers that unseeded sessions now also write — is ignored by the reader or already handled by it.
- The JSONL backend only. DSH also ships an opt-in SQLite persistence backend (@deepseek-ai/dsh-session-persistence-sqlite); it is not the default and is not read.

## Quirks (cont. 1)

- DSH records tokens, never dollars. usage is { inputTokens, outputTokens, cacheReadTokens?, cacheWriteTokens?, reasoningTokens? } with no cost field, so every call is priced from the shared tables. The buckets are disjoint on input; reasoningTokens is informational detail already included in outputTokens, as documented in the [DSH TokenUsage contract](https://github.com/deepseek-ai/deepseek-harness/blob/c291e7961a515f6d7af9304e7fd1d257929aef26/docs/subsystems/llm-streaming.md#tokenusage). CodeBurn preserves raw output and applies the shared inclusive-output rule to pricing, cached reads, and display. pi-ai routes do not persist separate reasoning detail. Complete valid usage keeps costIsEstimated false; incomplete or inconsistent usage is reported with a notice and marked estimated. An attempt without usage is omitted with a notice rather than represented as an exact zero.
- assistant/message usage wins over the assistant/chunk sample for the same (turn, step) — the two are adjacent reports of one API call, not two calls. A late chunk never overwrites a final report, so the two are never summed.
- The model comes from the message, not the request. data.message.source.model is what actually served the step; the current request/context model is the fallback, followed by request/header. A changed header model clears the previous context fallback. The provider field there (deepseek-official) is the upstream LLM route, not the tool — the codeburn provider name is always dsh.
- A forked session's log replays its parent's events. v0/v1 use header seedLength only when parentSession is present, preserving the legacy non-fork behavior; v2/v3/v4 use the last session/end-seed marker carrying { inherited: true } (v4 unseeded sessions also write untagged markers, which define no cut). CodeBurn excludes the inherited prefix to avoid billing the parent's calls twice.

## Quirks (cont. 2)

- user/message also carries agent-injected context (runtime snapshots, skill bodies, file-change notices) under source.kind: 'plugin'. Only kind: 'user' messages become the preview.
- Delta chunks are packed. Runs of streamed deltas are stored as text-chunks / reasoning-chunks / tool-call-chunks storage rows rather than one event per line. They carry no usage and no tool identity the tool/call event lacks, so they are ignored — as is any event type the parser does not know.
- A torn final zstd frame is ignored. A crashed writer leaves an incomplete trailing frame; the complete frames before it parse normally. A structurally corrupt file is skipped whole with a notice rather than throwing.
