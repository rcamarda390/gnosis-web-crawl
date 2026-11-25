---
title: "Changelog: Fixed (CLI)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (CLI)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-79.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-81.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (CLI).

## Fixed (CLI)

- Copilot claude-haiku-4.5 store rows now price correctly instead of $0. The Copilot session-store.db writes the model as claude-haiku-4.5 (tier-first, dot), but no pricing alias existed for that raw id, so calculateCost returned $0 while GitHub billed the real Anthropic rate (e.g., $0.0063536 for a sampled request). Added an alias to the existing correctly-priced claude-haiku-4-5 row (no new rate invented). The daily cache bumps from v26 to v27 to force re-derivation of already-finalized days, since this id has no self-heal via prefix fallback. (#1093)
- A pull request no longer swallows a whole repo's spend. The working-directory correlation rule attributed every session sharing a checkout with a PR-linked session, with no time bound — a repo whose only captured PR link was pasted once attributed a month of unrelated work (129 of 131 sessions on real data) to that PR. Checkout evidence now only attributes sessions overlapping the linked sessions' own activity window. (#961)
- Shell reads finally count as reads. rg, grep, cat, git log and friends were invisible to the read-edit-ratio detector (90%+ of real reads uncounted on bash-first workflows) while every Bash call counted as a verification step, so edit → grep → edit scored as rework. One shared read-shaped-command classifier fixes both detectors; unknown or mutating commands keep the old behavior. (#941, thanks @laulpogan)
- Phantom corrections from injected skill prose. The user-correction detector matched "the wrong answer" inside a templated skill prompt, counting the same non-correction four times on real data; "answer" left the wrong-<noun> pattern list, concrete artifacts (wrong file, wrong approach) still count. (#952)
- Pricing coverage is floored, never rounded. 99.6% coverage with unpriced calls outstanding rendered as the "100%" reserved for genuinely complete pricing, contradicting the unpriced-model warning on the same screen. Applies to the TUI panel and the web dashboard. (#786, #783)

## Fixed (CLI) (cont. 1)

- Model efficiency one-shot rate showed 10000% in the web dashboard. The payload field is already a percent; the dash multiplied by 100 again. (#958)

- Copilot CLI sessions report their input and cache tokens. The Copilot CLI writes the same producer: 'copilot-agent' in its session.start events that VS Code transcripts carry, so content-based detection classified every CLI session as a transcript and skipped its session.shutdown rollup — the only place the CLI records input, cache-read and cache-write tokens — leaving cache hit rate at 0.0% and dramatically underreporting cost. Whether a file is a transcript is now decided by where discovery found it, never by its contents. Resumed sessions, whose legs each append a cumulative rollup, are billed as per-leg deltas so a growing session never double-counts or goes stale; the GitHub Copilot desktop app writes the same session store, so its usage is covered by the same fix. The copilot session cache takes a parse-version bump and the daily cache bumps from v16 to v17 for the one-time re-parse that heals already-recorded days whose logs still exist. (#944)
- Copilot CLI subagent runs are attributed to their agent. Newer CLIs announce delegation with subagent.started/subagent.completed rather than subagent.selected, so delegated turns lost their agent label; the label now also clears when the subagent completes instead of bleeding onto the parent's later turns. Rides the #944 re-parse, so already-cached sessions gain the attribution. (#944)
