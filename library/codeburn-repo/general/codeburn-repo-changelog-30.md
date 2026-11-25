---
title: "Changelog: Fixed (cont. 16)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 16)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-29.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-31.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 16).

## Fixed (cont. 16)

- Codex sessions routed through codex-cliproxy-gateway now price as the model they wrap instead of silently reading $0. That gateway keeps Codex's own OpenAI OAuth routing native and forwards only cliproxy/* model ids to a local CLIProxyAPI, so every routed session lands in the rollout with a cliproxy/<id> model name, sometimes with a CLIProxyAPI provider path behind the wrapper, e.g. cliproxy/zcode/glm-5.3-flash. No such name matches a pricing row, so the tokens were counted but the dollars were not: the largest line of a day could sit at $0, and because the models table hides zero-cost rows, routed spend looked absent rather than unpriced. The cliproxy/ wrapper now peels like the other routing wrappers (OrcaRouter, Cline Pass, cmd/, …), and zcode joins the known vendor namespaces so a provider path strips to its priced glm-* leaf; an unknown vendor behind the wrapper still fails closed rather than pricing at a coincidental row, and routed rows keep their Codex provider while displaying the wrapped model's name. (#1364, #1439)
- Codex sub-agent rollouts no longer double-count their parent's usage. A thread spawned as a sub-agent replays its parent's history, including every token_count event with its original timestamp, and names the parent under source.subagent.thread_spawn.parent_thread_id rather than forked_from_id, so the fork guard never saw it and the replayed prefix was counted again per child. The parent id is now read from either field, and the replayed events drop like a fork's. On a corpus with 381 spawned children this removed 405 duplicate calls and 403,712 duplicate cache tokens; rollouts without sub-agents are unchanged. Fixes #1380. (#1383)

## Fixed (cont. 17)

- Codex requests stay distinct when a rollout carries no cumulative usage total. The cumulative guard and the all-zero deduplication key collapsed subsequent requests whenever total_token_usage was absent, and keying on the last usage alone also lost distinct requests that happened to report equal token counts. The guard now applies only to a finite, non-negative reported total; absent, null and partial totals are treated as missing identity rather than as zero; and the fallback identity is the source path plus the physical record offset, which keeps equal-usage rows apart and stays stable across re-reads of the same file. No cross-file replay-deduplication claim is made when cumulative identity is unavailable. The Codex result cache and the provider and session caches are invalidated, so existing aggregates re-parse. (#1264) Thanks @roy-tong.
- A Devin step run on gpt-5-3-codex-xhigh is priced at the Codex row it names, not the base gpt-5 one. Devin writes the model's minor version with a dash, and that spelling has no pricing row, so lookup fell through to gpt-5 and undercharged every Codex-backed step by $0.50 per million input tokens. The id is now normalised to gpt-5.3-codex-xhigh for pricing, the same rewrite the display name already used. (#1469)
