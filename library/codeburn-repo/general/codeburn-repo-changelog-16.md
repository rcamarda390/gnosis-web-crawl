---
title: "Changelog: Added (macOS) (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (macOS) (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-15.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-17.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (macOS) (cont. 2).

## Added (macOS) (cont. 2)

- The menubar tells you when a vendor resets your quota early. Vendors sometimes reset a usage window ahead of schedule as a goodwill gesture; CodeBurn showed the new percentage but never said it had happened, so the free capacity went unused. Two signals now catch it on the refresh lifecycle that already runs, with no new polling: a reset time that jumps to a new cycle while the stored one still had time to run, and usage emptying (a fall of at least 40 points landing at or under 10%) while the advertised reset time stands still. A system notification through the existing notifier names the provider, the window and the lead, worded for the signal that saw it ("Claude's weekly limit reset 18h early. You're back to 100%." when the cycle rolled over, "Claude cleared your weekly usage 18h before its reset. You're back to 100%." when the counter emptied but the reset time held). One goodwill reset is one notification per provider however many windows it empties, and a reset already announced is never announced again after a relaunch, or when the vendor briefly serves the old cycle back. It stays silent on a normal scheduled reset, a plan change, clock or timestamp skew, a window appearing or disappearing between fetches, a window's first observation, a reconnect after a terminal failure or a fresh bootstrap, and a window whose length the adapter does not validate; a missing or malformed stored reading is no opinion rather than an event. Settings → General → Notifications turns the notification off, default on. Claude is the provider wired up today, because it is the one whose quota readings are persisted. Closes #725. (#1329, #1452) Thanks @ozymandiashh.

## Added (macOS) (cont. 3)

- Codex gets the same early quota-reset notification Claude gets. Its windows are keyed by a pre-localization label, so a language switch or the "limit reached" suffix no longer drops the stored baseline, and when a provider reports absolute usage a spend-cap increase is no longer mistaken for a cleared counter. The detector had also dropped additional-limit windows that were already at 0 percent used before checking them, so a per-model window that reset early to zero was never recorded; those windows are included now. (#1339, #1490) Thanks @ozymandiashh.
- The macOS menu bar tells you when an update is available. The background poll that already runs posts one notification per new version pair, app or CLI or both, deduped by a stored stamp so the repoll stays quiet until a newer release, and clicking it runs the same full update the Check for Updates button does. Settings > General gains a switch, on by default; with it off nothing is posted and no permission is requested. Authorization is asked the first time a notification would actually post, never at launch, and a manual check still shows its result in an alert rather than a notification. Closes #1261. (#1283)
