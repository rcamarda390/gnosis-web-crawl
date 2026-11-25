---
title: "Antigravity: Storage format"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/antigravity.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Antigravity: Storage format."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-antigravity-3.md
---

# Antigravity

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/antigravity.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Antigravity: Storage format.

## Storage format

Protobuf and SQLite.

### SQLite .db Files
Native Antigravity Desktop, IDE, and CLI sessions store structured state in SQLite databases under ~/.gemini/<app>/conversations/<id>.db:

1. gen_metadata (Model Generations):
   - Each row represents a completed LLM completion turn.
   - data BLOB Protobuf:
     - Field 1 (ChatModel): Token usage (Field 4, see Accuracy), model config id (Field 19, e.g. gemini-pro-default), key/value metadata including model_enum (Field 20), display name (Field 21, absent in the standalone app), and generation timestamp (Field 9 -> Field 4).
     - Field 2 (stepIndices): Packed varints listing the exact steps.idx rows produced during that generation turn.
     - Field 4: Generation UUID used for deduplication (<cascadeId>:<responseId>).
2. steps (Execution Steps & Tools):
   - Monotonic step records (idx, step_type, status, metadata).
   - metadata BLOB Protobuf:
     - Field 4 (ToolCallMetadata): Contains call_id (Field 1), canonical tool_name (Field 2), and argumentsJson (Field 3).
     - Standard tool calls are mapped directly:
       - run_command: populates bashCommands.
       - call_mcp_tool: extracts ServerName and ToolName as mcp__<server>__<tool>.
       - view_file: scans AbsolutePath for SKILL.md to identify activated skills.
       - invoke_subagent: parses Subagents array for subagent archetype roles.
       - Assistant-to-assistant replies (send_message) are explicitly excluded from developer tools.
3. Concurrency & Lifecycle:
   - Operates in SQLite WAL mode.
   - Transient database write locks during progressing sessions propagate SQLITE_BUSY to allow automatic retry on the next refresh pass.
   - In-flight steps (status = 2) settle into subsequent generation records once completed.
   - User-cancelled turns (status = 7) commit partial token spend to gen_metadata.

For older .pb files, cascade and response objects map to ParsedProviderCall directly via the language-server RPC.

## Accuracy

The usage message is exa.codeium_common_pb.ModelUsageStats; field numbers
come from the descriptor embedded in the language_server binary and match the
RPC JSON names:

| Field | Name | CodeBurn |
|---|---|---|
| 1 | model (enum, e.g. 1016 = MODEL_PLACEHOLDER_M16) | not read; the same id comes from the model_enum key |
| 2 | input_tokens (uncached) | inputTokens |
| 3 | output_tokens (= 9 + 10) | fills outputTokens when 9 and 10 are missing or disagree |
| 4 | cache_write_tokens | cacheCreationInputTokens |
| 5 | cache_read_tokens | cacheReadInputTokens |
| 6 | api_provider (24 = API_PROVIDER_GOOGLE_GEMINI) | ignored |
| 9 | thinking_output_tokens | reasoningTokens, billed at the output rate |
| 10 | response_output_tokens | outputTokens |
| 11 | response_id | dedup key |
