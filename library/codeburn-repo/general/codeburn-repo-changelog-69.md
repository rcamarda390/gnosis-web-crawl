---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-68.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-70.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed.

## Fixed

- Hermes sessions that keep running after a day is sealed no longer lose later token and cost growth. A sidecar ledger under the CodeBurn cache records last-seen lifetime totals per (profile, sessionId) and emits observation-time deltas (weight 0) so a sealed day stays put while today's growth still lands. An all-zero reset is visible to the cursor after discovery filtering, so a later 40 is +40 rather than a silent shrink. Explicit $0 is treated as recorded. Ledger publication failures are retryable and hold the daily watermark. (#916)
- codeburn doctor now probes the five remaining fixed-location providers. codebuff, devin, gemini, kiro, and mistral-vibe implement probeRoots() through the same resolvers discovery uses, so a silent zero is distinguishable from a missing install. Codebuff reports all three manicode channels unless a factory or CODEBUFF_DATA_DIR pins one; Devin reports transcripts plus sessions.db, not the parent; Gemini reports only ~/.gemini/tmp; Kiro reports pre-filter candidates (empty CLI/v2 skipped, empty agent/workspace fall back); Mistral Vibe reports the joined sessions dir. Missing defaults still appear. Thanks @therickfactr. (#899)

## Fixed (cont. 1)

- Subscription SKUs are classified from real product ids, and a false-positive built-in can be opted out. codex-auto-review consumes ordinary Codex usage ([openai/codex#32224](https://github.com/openai/codex/issues/32224)) and is priced as GPT-5.5 on #1056, so treating it as $0 hid real spend - it left the flat-rate list. Warp's product id is auto, not the synthetic warp. kimi-for-coding-highspeed (the SKU #968 was filed around) is now honestly $0. big-pickle was dropped: it appears under OpenCode, not as a cited ClinePass codename. codeburn model-flat-rate --remove now opts out of a built-in, so a wrong classifier entry can warn again without waiting for a release. The daily-cache config hash now always includes the flat-rate section (even when empty), so the first run after upgrade re-derives every stored day once from the warm session cache. (#968, #1050)

## Fixed (cont. 2)

- Codex MCP and skill usage is attributed from every shape Codex records a shell command in. mcp-cli call <server> <tool> was only recognized when the command arrived as function_call arguments (#656). Codex has two other shapes for the same exec: its custom-tool transport records the shell tool as a custom_tool_call whose payload is an input program rather than arguments, and its item model repeats a finished command as event_msg/item_completed carrying a CommandExecution item with an argv command. Both reached the Bash counter and neither reached the matcher, so a CLI-wrapped MCP call stayed absent from the MCP breakdown exactly as before the fix. All three shapes now feed one classification pipeline. The same pipeline learns skills: Codex has no skill tool, so loading one is a shell read of the skill's SKILL.md, and those reads landed entirely under Bash with the Skills dimension empty. A read counts as a skill load only when the command segment starts with a file-reading binary (cat/bat/sed/head/tail/less/more) and the path it reads ends in <name>/SKILL.md; the skill is <name>, the same key pi derives for a native skill read (#588) and the same vocabulary the Claude parser records from the Skill tool. A grep/rg/ls that merely mentions a SKILL.md is a search near the file, not a skill load, and stays plain Bash. This is attribution only - no call, token or cost figure moves, and a command carried by both a response item and an item-model item is attributed once. On a 1,397-rollout corpus: Skills went from empty to 7 skills over 35 turns (55 attributions), Bash was unchanged at 42,170, and cost, calls, tokens, sessions, daily, models and projects came back identical. Cached Codex sessions re-parse once (CODEX_CACHE_VERSION 13 → 14 and the codex parse version both move; without them the fix is invisible on a warm cache). Thanks @chr-evensen. (#478)
