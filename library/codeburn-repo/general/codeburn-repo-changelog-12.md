---
title: "Changelog: Added (cont. 6)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 6)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-11.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-13.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 6).

## Added (cont. 6)

- A model billed through a different door is its own row, on every surface. Claude Code with CLAUDE_CODE_USE_BEDROCK=1 and Hermes on its bedrock provider record Bedrock's id (anthropic.claude-haiku-4-5-20251001-v1:0, openai.gpt-5.6-luna) where a direct session records the vendor's; Hermes also records the door itself in billing_provider, which is how a Bedrock session is told apart from a direct one when the model id is the same. Those rows either surfaced as raw ids or, aliased to the friendly name, would have merged with the direct row, hiding which account the spend landed on, and so how much of the month was metered API usage on top of a subscription. Every report now keys model rows on one function, modelRowKey: the short name plus the door's label, so Haiku 4.5, Haiku 4.5 (Bedrock) and Haiku 4.5 (Bedrock us) (the cross-region profile, a dearer SKU) are three rows in codeburn models, the dashboard and the menubar payload's topModels alike, where before models and the menubar could disagree. The route rides on the call (route), and codeburn models --format json reports it per row. Pricing is untouched: it runs on the raw id. Daily cache moves to v33 (day.models keyed by the row key, so a column-sourced route survives into finalized days); Hermes sessions re-parse once. Closes #1449, #1450. (#1448) Thanks @ulises-c.
- models, sessions, export and audit can be filtered by billing route and billing mode. --route direct|bedrock|openrouter and --billing metered|subscription cut to the matching calls, and a session that mixes them contributes only the calls that match, keeping its session linkage. Provenance comes from what the provider recorded rather than being guessed from the model id: Hermes included is subscription-covered and actual, an explicit $0 included, is metered; OpenCode's own provider column supplies the OpenRouter and Bedrock routes; everything else stays unknown. (#1486) Thanks @ulises-c.

## Added (cont. 7)

- Every codeburn serve --stdio response carries the generation it was built from. Each answer the resident process derives advances a counter, and the response reports it with the moment that derivation happened ({"generation":{"n":4,"at":"2026-09-17T08:12:44.019Z"}}); an answer served from the memo carries the stamp of the derivation it came from, not the moment it was handed over. A client holding several panels can tell which of them share one reading of the corpus and show a single clock for it instead of one per panel. The stamp deliberately does not describe a day range: a menubar payload answers for its period but also carries a year of daily history and the live session list, so the request's own period would have described only part of it. (#1467)
