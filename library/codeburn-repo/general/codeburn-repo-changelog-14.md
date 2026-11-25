---
title: "Changelog: Added (cont. 10)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 10)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-13.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-15.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 10).

## Added (cont. 10)

- Per-model token counts sit beside per-model cost in the desktop Overview and the macOS menubar Models rows. A menubar row gains a secondary line such as 12.3K in · 4.5K out · 67.8K cache read under the model name, with its cost staying on the primary line, and the Overview models table gains a Cache read column. The desktop Models tables keep observed token counts visible for models that have no attributed cost, where usage was previously hidden. Counts are carried through both fresh-session and durable-day aggregation using the same model-name grouping as cost and the same billable-output normalization, so reasoning tokens are added only where the provider reports them separately. Cache read means reused input; cache pricing was already included in attributed cost, so this exposes usage without changing any total, and cache write stays a separate payload field surfaced in the macOS accessibility description. The new fields are optional: older payloads still decode, a missing count stays unknown and renders as an em dash rather than a fabricated zero, a known zero prints as 0, and an alias merge whose contributors disagree presents no partial count. The all-provider Overview table now reads from the period-scoped model rows rather than a union of each day's top-five history, which makes its numbers period-accurate; the period list is uncapped (#1318), so the table keeps every model with usage in the period. Status snapshot revision 9 invalidates older cached payloads once so an unchanged session corpus also receives the new fields; daily and session cache formats and stored history are unchanged. (#1315, #1443) Thanks @ozymandiashh.

## Added (cont. 11)

- codeburn quota and the desktop Plans page report the ZCode (z.ai coding plan) allowance. The adapter calls the same usage endpoint the ZCode app's own coding-plan browser calls, reading its access token read-only out of that webview's local storage journal, newest journal first and last write of the key wins. The stored token carries no expiry claim, so a rejected login shows up only as a body-level code on an HTTP 200; that is read before the limits are parsed and reported as an authentication error rather than a parse failure. (#1347) Thanks @ozymandiashh.
- Antigravity sessions report their tool calls, bash commands, MCP tools and skills instead of nothing. Token usage was read from the conversation database while the tool arrays were hardcoded empty, so codeburn today, codeburn tools and codeburn report showed zero tool activity for every Antigravity session. The provider now reads the steps table alongside gen_metadata and decodes the tool-call metadata, so run commands, MCP invocations and skills reach the breakdowns. Closes #1455. (#1456) Thanks @dcaldr.
- Models are coloured by capability tier rather than by provider in the web dashboard. Flagship, Premium, Balanced, Fast and Other are assigned from the model itself, and the Spend charts, the Sankey flow and the Models tables use one colour per tier, so the same model reads the same everywhere. Closes #1162. (#1169) Thanks @ksp2000.
