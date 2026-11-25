---
title: "Changelog: Added (cont. 8)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (cont. 8)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-12.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-14.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (cont. 8).

## Added (cont. 8)

- Grok Bot, xAI's desktop agent app, is a provider. CodeBurn reads the transcript mirror the app keeps in its Electron userData directory (sand-client-persistence), one session per bot, named after the bot the way the app's own sidebar names it. A conversation is grouped into one call per request, and a run the bot woke itself for (a Routine on a schedule, a handoff resumed, a message from another bot) is emitted without a human prompt, so the task classifier does not read it as something you asked for. The mirror records no tokens, no cost and no model id anywhere, so every figure is estimated from message text at xAI's published grok-4.6 rate and every cost is marked estimated; the mirror also keeps only the most recent entries per bot, so a lifetime total covers what is still there. This is the desktop app, not the Grok Build CLI, which stays the separate grok provider. codeburn quota gains a Grok Bot row: the app's "Weekly usage" reading is a Cursor dashboard call, and CodeBurn makes it with the Cursor IDE's own unencrypted token rather than decrypting Grok Bot's copy, so the row is Grok Bot's allowance only while the Cursor app is signed into the account Grok Bot uses, and says "not signed in" otherwise. (#1462)
- Kimi Code sessions now show up in the live-sessions block. A Kimi session whose agents/*/wire.jsonl was written inside the liveness window is reported as kimicode, with its project, the model of its last request and the activity of its sub-agents folded in. (#1354)
- Live Kimi Code sessions show their context ring. The row reads the context Kimi measured after the last turn and the window it requested from the tail of the session wire, the same numbers Kimi prints in its own footer. (#1358)

## Added (cont. 9)

- CodeBurn tells you when OpenAI banks a limit reset on your Codex account. These grants (the "banked" or "goodwill" resets that restore a rate-limit window early) are sometimes announced and sometimes not, and until now the only way to notice one was to go looking. The reset-credit inventory CodeBurn already reads on every Codex quota refresh is now compared against the previous reading: a credit seen for the first time posts one notification naming what was granted, when it landed and how many you have available to use. The first reading after connecting is a baseline, not news; a credit that disappears because you spent it says nothing; a failed fetch or a malformed payload is treated as no opinion rather than as an empty account, so reconnecting does not re-announce what you were already told; and the fired event is persisted next to the existing quota snapshots, so a relaunch does not repeat it. Settings → Notifications gains a switch for it, on by default. The count and the most recent grant also appear in the Codex Plan tab, in the agent-tab quota hover card, and as a Limit resets · … line in codeburn quota (text and --format json), worded identically on both sides. No new endpoint, no new polling loop and no new data source: this reads fields off a response already fetched on the existing cadence, per the rule #702/#724 established. CodeBurn never spends a credit: this is a notice only. Closes #725. (#1328)
