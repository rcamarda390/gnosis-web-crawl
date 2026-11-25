---
title: "Changelog: Fixed (money) (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (money) (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-7.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-9.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (money) (cont. 1).

## Fixed (money) (cont. 1)

- Pricing and aliases: a model maker's own price wins over a reseller's, kimi-for-coding priced by the model it served on the call date, Mistral Large 4 at its preview rate, Devin SWE-2 at Cognition's list rate, grok-4.6 at xAI rates, DeepSeek v4 and gpt-5.6-codex invariants restored, and Antigravity cache reads counted. (#1653, #1676, #1656, #1674, #1652, #1577, #1655)
- Bundled prices refreshed: Sonnet 5.5 cache read $0.20 to $0.10; Haiku 5.5 and GPT-6.1 Sol rows added. (#1697)
- Projects add up. Daily project split is keyed per real path, Claude calls go to the project of their own working folder, project rows take money from the day set only, the git origin walk stops at the folder's own repo, and clones group by origin. (#1679, #1689, #1708, #1707)
- Cache upgrades keep history exact. One timezone per daily cache with the last seven days re-derived on seal, midnight-straddling turns kept whole, and a timezone change during an upgrade no longer loses or inflates days. (#1696, #1709, #1713)
- Currency: with no exchange rate available, amounts show in USD instead of a foreign symbol; the last cached rate is used whatever its age. overview no longer prints $0.0,028. (#1715, #1714)
- Optimize findings are honest. Low-worth sessions no longer flag delivered or editing sessions (lifetime claim $2,499.60 to $449.90 on one machine), and deferred MCP tools are priced as name lines, once per call. No cost totals move. (#1719, #1720)

## Fixed

- Antigravity: a response without a model no longer drops the whole session, and the Gemini 3.8 Flash placeholder maps to its real model. (#1712)
- Providers: OpenClaw per-agent SQLite store, Mistral Vibe Unified Harness, DeepSeek Harness v4, Grok Build logs/unified.jsonl, Kimi Code state.json cwd, Hermes in Windows local app data, Copilot and Cursor under redirected APPDATA and XDG roots, Claude 3p Cowork sessions on macOS, Crush projects registry, ZCode PR links, Antigravity tool parsing, Antigravity 2.16 quota decoding and model fallbacks, Copilot OTel conversations on their workspace. (#1526, #1599, #1612, #1677, #1688, #1617, #1624, #1579, #1510, #1581, #1620, #1667, #1712, #1555)
- Claude quota recovers an expired login from where it came from (macOS Keychain). (#1516)
- Compare skips a provider whose discovery fails, and no longer requests a model pair the period does not list (nonzero compare exits went from 9 installs to 81 between 0.9.24 and 0.9.25). (#1643, #1721)
- Desktop status, yield and act no longer disable serve after slow replies, and GLM-5.3 shows as Flagship and its Flash variants as Fast. (#1644, #1598)
- Windows Capacity Dock shows multi-profile Claude data. (#1594)
- Docs: Claude Cowork cloud tasks from Oct 6 and other Claude Code usage not in transcripts are not tracked locally. (#1639, #1693)

## Internal

- Signed macOS menu bar and desktop workflows import the Developer ID cert in CI. (#1731)
- Stray dist-* build folders removed and ignored. (#1704)
- npm run dev works on Windows. (#1629)
- Test and CI hang fixes. (#1559, #1576, #1649)
- Dependency and security updates, including lockfile fixes for open alerts. (#1699 and Dependabot)

## Thanks

@ozymandiashh, @uttamdeb, @Swizzy, @iliaal, @dcaldr, @ptstory, @sm0keyyy, @JaylyDev, @akapti, @oEscal, @Yi-111-a, @mvanhorn, and for the reports behind fixes @paulodearaujo, @bulwahn, @jDegut, @kelchm, @Brandin and @AleksandrLiadov.
