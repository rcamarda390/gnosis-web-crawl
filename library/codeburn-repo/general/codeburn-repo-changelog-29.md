---
title: "Changelog: Fixed (cont. 13)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 13)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-28.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-30.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 13).

## Fixed (cont. 13)

- OpenCode's session-level fallback now bills reasoning tokens at the output rate. When none of a session's messages produce a priced call, codeburn falls back to the totals on OpenCode's session row, and that path handed tokens_output alone to the pricing table while still reporting tokens_reasoning separately, so a reasoning model's thinking showed up in the token breakdown but was never charged (4,000 reasoning tokens on Sonnet 4 left a $0.11 session priced at $0.05). OpenCode itself charges reasoning at the output rate and codeburn's per-message path already did; the fallback and the per-message path now both go through billableOutputTokens, the same rule the cache-rehydration path uses, so the three can't drift apart again. Displayed token totals are unchanged. Fixes #1334. (#1342) Thanks @ozymandiashh.

## Fixed (cont. 14)

- The Overview model table lists every model with usage in the period instead of stopping at twenty. The period-scoped model list the table reads is no longer cut at 20 rows by the payload: on a machine with 47 models every local and free model (qwen, llama, deepseek, gemini, grok) had dropped out of the table, exactly the rows whose $0 cost ranks them last, while the same change was busy making those models visible in the Models tables. Every consumer that wants fewer rows already slices its own (the desktop hero takes 8, MCP tables take 5 or the caller's limit) and the macOS menubar reads a per-session list, so nothing else renders more. Two smaller items from the same review: the menubar Models row's compact token count gains a billions rung, so a period cache-read total past a billion reads 12.3B instead of 12345.7M, with the exact value still in the row's accessibility text, and the CLI tables gain the same rung through formatTokens (a codeburn models totals row now reads 29.9B instead of 29870.8M); and the desktop Models tables stop dimming the calls column on unpriced rows, because calls are observed usage like the token columns, not a pricing artifact, while cost/saved keep their dashes and the add-alias affordance. In the shipped app unpriced rows do not reach that table yet: codeburn models defaults to minCost: 0.01 and drops rows whose cost and savings are both under $0.01, and the desktop's codeburn:getModels passes no --min-cost/--unpriced, so the change only takes effect once that filter is addressed (tracked separately). Status snapshot revision 9 invalidates older cached payloads once, so a warm snapshot cannot keep serving the truncated 20-row list; daily and session cache formats are unchanged. Fixes #1318. (#1443) Thanks @ozymandiashh.

## Fixed (cont. 15)

- An unpriced Bedrock model now reaches the Unpriced list instead of being treated as free local inference. Claude Code with CLAUDE_CODE_USE_BEDROCK=1 records Bedrock's foundation-model id, which ends in a -[v]<major>:<minor> version (anthropic.claude-haiku-4-5-20251001-v1:0, openai.gpt-oss-120b-1:0). The local-model heuristic read that colon as an Ollama :tag, so a Bedrock model with no pricing row was classed as expected-free: it was excluded from codeburn models --unpriced, from the unpriced warning and from the pricing-coverage denominator, and its metered spend showed as $0 with nothing flagging the gap. The version shape is now exempted before the tag rule runs; Ollama and LM Studio tags are unaffected. (#1463) Thanks @ulises-c.
- Model tables add up to the headline above them. codeburn report --format json took its totals from the durable daily cache but built its model rows from surviving sessions, so on a long period the rows summed to less than the headline; they now come from the same days the headline and the daily rows do. Days recorded before CodeBurn tracked usage per model kept their cost and calls but had nothing to attribute them to, and that money simply went missing from every model table. It now shows as a row named "Unknown (carried)": the same figure, named instead of silently dropped. (#1468)
