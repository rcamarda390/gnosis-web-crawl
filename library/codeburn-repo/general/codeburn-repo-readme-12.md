---
title: "codeburn-repo README: Questions (cont. 7)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Questions (cont. 7)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-11.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-13.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Questions (cont. 7).

## Questions (cont. 7)

<details>
<summary><strong>On a subscription the dollars are an estimate. What is estimated and what is measured?</strong></summary>

The tokens are measured for most tools. Claude Code, Codex, Gemini, Zed, OpenCode and others write real per-call input, output and cache counts into their own session files, and CodeBurn reads those rather than guessing. The price applied to them is published API pricing, so the dollar figure is arithmetic on measured tokens, not a guess about your bill. A few tools record no counts at all, so Cursor, Kiro and some Copilot sessions are estimated from content length, and those are marked estimated in the tables. Claude Code also bills some calls it does not write to its transcripts: some advisor calls, and subagent replies that keep only part of their usage. For those, CodeBurn can show less than Claude Code's own cost counter. codeburn audit prints a row per provider and model saying where every number came from.

The JSON outputs say it per call. export -f json gives every record a costBasis of recorded (the tool's own figure), calculated (measured tokens at published prices), estimated (guessed tokens), included (covered by a subscription, $0) or unpriced (no known price, $0), and sessions, days, sessions --format json and MCP get_usage carry the share of cost from each of the first three. Since codeburn.export.v3 the JSON uses fixed camelCase keys (cost, apiCalls, inputTokens, ...) with the currency stated once in currency.code; CSV headers are unchanged. New keys like this can still appear under v3.

</details>

<details>
<summary><strong>Where do the prices come from, and what if a vendor changes them?</strong></summary>

## Questions (cont. 8)

From [LiteLLM](https://github.com/BerriAI/litellm), fetched and cached for 24 hours under ~/.cache/codeburn/, so a change reaches you within a day of LiteLLM picking it up. The common Claude and GPT models also carry bundled fallback prices, so a lookup miss falls back to a known rate for those. Anything else shows as unpriced rather than guessed. If a model shows $0 its name matched no price row. codeburn models --unpriced lists those ids, codeburn model-alias points a proxy-rewritten name at the real model, and codeburn price-override sets exact rates yourself. On an enterprise agreement, codeburn price-discount set <provider|model|model:kind> <percent> takes your contracted percentage off calculated costs, while recorded costs stay as the tool billed them. A session is priced with today's rates when it is read, not with the rates of the day it ran. See [Configuration](by-subject/codeburn-repo/docs/codeburn-repo-docs-configuration.md).

</details>

<details>
<summary><strong>Claude Code deletes its sessions after 30 days. Does my history go with them?</strong></summary>

The daily numbers do not. CodeBurn keeps a durable daily history under ~/.cache/codeburn/, holding each day's cost, tokens and per-project and per-model split for ten years, so codeburn report and codeburn status keep answering for days whose transcripts are gone. The per-session detail does go, because it only ever lived in the transcript. So anything that reads sessions, codeburn sessions, models, spend and compare-periods, will show less for an old range than report does for the same range. Compare periods lists those days by name with their unexplained amount instead of quietly folding them into the totals.

</details>

<details>
<summary><strong>What actually leaves my computer, and how can I check?</strong></summary>
