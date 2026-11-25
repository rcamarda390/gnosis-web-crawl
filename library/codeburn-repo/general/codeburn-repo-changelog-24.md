---
title: "Changelog: Fixed (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-23.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-25.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 1).

## Fixed (cont. 1)

- Warp's own billing figures now survive the cache instead of being replaced by a token estimate on every read. 0.9.25 taught the Warp parser to read what Warp actually charged a conversation (total_provider_cost_in_cents, then the total_charged_usage cents, then credits_spent at the published credit rate), but warp was missing from the reported-cost pass-through in the session cache, and every non-Claude/Codex provider reaches a report only through that cache, so the derived dollars were dropped on the cold run too, not just on a warm one. Every Warp read, in the CLI, the menu bar and the desktop app alike, was re-pricing the conversation from the token floor against the aliased LiteLLM model. On a three-conversation fixture that is $0.15 reported against $1.22 actually billed. A billing-derived cost is now carried through the cache and frozen at the billed amount; a conversation with no billing record keeps storing no cost at all, so it is still re-priced from its tokens and a later pricing update reaches it. Warp's parse version and the daily-cache version are bumped, so already-cached calls re-derive once and finalized days rebuild from Warp's durable sqlite. Call counts do not move, so no day can be double counted or lowered by the rebuild. (#1511)

## Fixed (cont. 2)

- A provider-scoped run no longer vouches for providers it never walked. SessionCache.complete was one flag for a scan that is scoped on two axes, so a Claude-only refresh could stamp the whole cache complete while another provider still had discoverable sessions, and those sessions stayed missing until a full refresh repaired it. Completeness now lives per provider section: a scoped run marks only the provider it walked, an unscoped run marks every section and the whole-cache flag, which is the only thing that can speak for a provider with no section at all, and a section with no flag of its own falls back to the whole-cache flag so an existing cache still reads. That replaces the first fix for this, which withheld the stamp by running a second unfiltered discovery in the stamp path and left scoped users re-entering cold hydration on every run. Addresses #912. (#1229, #1303) Thanks @earbona23.
- The macOS menu bar finds a Nix-provided Node. The CLI is launched through /usr/bin/env, and on a nix-darwin machine node lives in the per-user profile, which was in none of the locations the app adds to PATH, so every spawn died with env: node: No such file or directory and the popover showed no data at all. It presented as a sudden break rather than a constant one, because a macOS update deletes the launchd user path configuration the app had been inheriting those directories from. The per-user profile directory is part of the augmented PATH now. (#1263) Thanks @sm0keyyy.

## Fixed (cont. 3)

- The macOS menu bar runs the CLI with the Node beside it, not a version manager's default. The published launcher starts #!/usr/bin/env node and the inherited PATH was searched first, so on an nvm machine whose default alias is older than the 22.13 the CLI requires every spawn exited with a version error and the popover read "Could not load Today" with nothing pointing at Node. When an executable node sits in the same directory as the resolved CLI, that directory moves to the front of PATH, promoted rather than duplicated if it was already there. (#1266) Thanks @TheCrazyAnt.
- The interactive dashboard no longer runs out of heap after a few days. dist/cli.js never set NODE_ENV and React is external to the bundle, so Ink loaded React's development reconciler, which since React 19.2 calls performance.measure() on every render, commit and component; Node keeps those user-timing entries in a process-wide buffer that nothing trims, and the dashboard re-renders on every progress tick, so the buffer grew by about 740 entries a minute until the heap limit killed it. The launcher now defaults NODE_ENV to production, which an explicit value in the shell still overrides, and the guard tick clears the user-timing buffer. Fixes #1268. (#1269) Thanks @giovanninibarbosa.
