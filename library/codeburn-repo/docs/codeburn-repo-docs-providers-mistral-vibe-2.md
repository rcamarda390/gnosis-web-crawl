---
title: "Mistral Vibe: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/mistral-vibe.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Mistral Vibe: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-mistral-vibe.md
---

# Mistral Vibe

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/mistral-vibe.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Mistral Vibe: Quirks.

## Quirks

- Usage is cumulative per session. Vibe does not write per-assistant-message token usage into messages.jsonl; token counts come from meta.json.stats.session_prompt_tokens and session_completion_tokens. CodeBurn splits assistant-message tools into their user turns for classification and distributes the cumulative token/cost totals across those assistant calls so session totals remain unchanged.
- Cost prefers Vibe's own session total. meta.json.stats.session_cost is used first. If it is missing, meta.json.stats.input_price_per_million and output_price_per_million are used with the active model config as a fallback. LiteLLM pricing is only used when Vibe provides no price data.
- Project names come from metadata. Discovery uses meta.json.environment.working_directory and falls back to the session directory name if that field is missing.
- Unified tool names carry their group (file_system.bash, ui.ask_user_question). CodeBurn drops the group before mapping, and a turn's tools are attached to its first call only.
- Tool calls come from messages. Assistant tool_calls[*].function.name is normalized to the standard CodeBurn names (bash to Bash, search_replace to Edit, etc.). Bash commands are extracted from function.arguments.command.

## When fixing a bug here

1. Identify the harness first. Legacy sessions require meta.json and messages.jsonl; Unified sessions use CURRENT, generations, chunks, and journals.
2. Check legacy meta.json.stats or Unified projection session.tokenUsage, never contextUsage.
3. Test journal rotation and appends against a warm CodeBurn cache, as well as legacy compatibility. See tests/fixtures/mistral-vibe-unified.md for fixture provenance.
