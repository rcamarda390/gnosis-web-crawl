---
title: "Devin: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/devin.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Devin: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-devin-2.md
---

# Devin

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/devin.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Devin: Quirks.

## Quirks

- committed_acu_cost is null in current Devin builds and is ignored; cost comes from tokens.
- Token metrics can live in step.metrics (standard ATIF) or step.metadata.metrics (legacy Devin). The provider checks step.metrics first, falling back to metadata.
- Step messages can be a plain string or an array of ContentPart objects (text/image). The parser normalises both when extracting user messages.
- Real transcripts mark the user turn with source: "user"; older ones set metadata.is_user_input. Either marks a step as the user's, so it is skipped and used as task text.
- Hidden sessions from sessions.db are skipped in discovery and parsing.
- Tool names come directly from tool_calls[].function_name; the provider assumes valid ATIF tool-call records.
- If SQLite is unavailable or sessions.db cannot be opened, the provider still parses transcripts without enrichment.

## When fixing a bug here

1. For usage total bugs, compare against the store's distinct requests:

   ```bash
   sqlite3 -readonly ~/.local/share/devin/cli/sessions.db "SELECT count(DISTINCT json_extract(chat_message,'$.metadata.request_id')) FROM message_nodes WHERE json_extract(chat_message,'$.role')='assistant'"
   ```

2. For cost bugs, check which pricing row the step's generation_model hits;
   an unpriced model costs $0 by design.

3. If project/model/timestamp metadata is wrong, inspect sessions.db, not the transcript.
4. If a hidden session appears, check the hidden column. Discovery can only
   hide sessions whose transcript filename matches sessions.id; parsing uses
   the transcript session_id when present.
5. Run tests/providers/devin.test.ts and tests/providers/devin-sessions-db.test.ts after parser changes. It covers token pricing against the pricing tables, timestamp parsing, deduplication, hidden sessions, sessions.db enrichment, ATIF v1.7 multimodal messages, and step.metrics vs metadata.metrics priority.

[atif]: https://github.com/harbor-framework/harbor/blob/main/rfcs/0001-trajectory-format.md
