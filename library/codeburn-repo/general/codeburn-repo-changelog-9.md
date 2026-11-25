---
title: "Changelog: Added"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-8.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-10.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added.

## Added

- Bundled pricing is refreshed, and the refresh can no longer drop a model's pricing or re-price a model it still covers. 5,942 primary entries against the 0.9.24 bundle (1,215 added, 182 repriced by upstream's own data; among the additions, the Grok Build family makes grok-4.6-build priceable so the Grok parser's authoritative-model rule now prefers the real modelUsage id), with the fallback moving from 203 to 212 entries. Three bundler rules make that true. Coverage carry is exact-key only: the runtime resolver (getModelCosts) looks the queried id up verbatim, peels segments and strips variant suffixes, but never adds a vendor prefix, so a ~x-ai/grok-latest primary does not answer a bare grok-latest query, and the first version of this carry, which also accepted a vendor-prefixed form, dropped exactly that way: 96 previously-priced fallback ids resolved to null while their model kept only a prefixed key. The completeness guard in the prefixed pass is strictly slot-filling: a richer upstream row may fill cache-write/cache-read slots an entry lacks, but only when its input and output rates are identical to the entry already present (every filled slot must also survive verbatim). Completeness alone was swapping in a different row's rates (grok-3 $3/$15 became $1.25/$2.50, mistral-large-latest $8/$24 became $0.50/$1.50; 43 input/output and 34 cache rates moved that way), which a refresh has no authority to do, and a sparser alias still cannot displace the publisher's entry (a nebius/MiniMaxAI/MiniMax-M3 row without cache-read rates can never replace the MiniMax entry that carries them). And what a refresh would otherwise drop stays priced: the previous fallback's entries and the previous primary rows the new upstream data dropped or renamed (this cycle, twelve ids: the gpt-image-2 family, the Bedrock marengo embeds, the friendliai llama-3.1 rows) carry forward verbatim into the fallback tier. Verified by resolving every id from either bundle through the real resolver: nothing that priced on 0.9.24 prices as null now, and no rate changed except where upstream repriced the row itself. (#1483) Thanks @ozymandiashh.

## Added (cont. 1)

- The desktop app and every reporting command can be scoped to the projects you choose. sessions, models, compare, audit, optimize, yield and spend now declare --project and --exclude and apply the filter at the one point they all funnel through. An absolute-path pattern is anchored to a path-segment boundary instead of matched as a substring, and a leading ~ expands. The desktop app gains a Projects pane that writes the same filter, with a search box and cost order: it lists projects for the whole history rather than the visible period, so a dormant exclude does not read as an orphan, it fails closed when the filter file cannot be read instead of quietly reporting unfiltered totals, it re-reads the filter when it changes outside the window, and it slices the 365-day history the menu bar reads so both agree. compare scopes its self-correction scan to the filtered projects, and web warns when a rooted pattern names no project. Closes #1276. (#1285, #1302, #1307) Thanks @mathieustan.
- Every aggregate in the desktop app opens the sessions behind it. A day bar, a model, a task category, a project and a pull request row each open a filtered session list with a detail drawer and navigation history, separating what a session contributed to the selection from its full cost. The CLI carries the same identities: sessions --format json --contributions reports per-session contribution segments, and the JSON report and the menubar payload gain the optional identity fields the app keys on. Each fetch is scoped by the Projects filter, so a drill-through never lists sessions the headline above it is not counting. Closes #1338. (#1316, #1350) Thanks @ozymandiashh.
