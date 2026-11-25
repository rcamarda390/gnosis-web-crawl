---
title: "Changelog: Fixed (cont. 18)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 18)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-30.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-32.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 18).

## Fixed (cont. 18)

- Four provider parsing and pricing attribution bugs. Antigravity stores the command basename for a run command instead of the full command string, so a secret passed in a flag no longer reaches the on-disk session cache. A Copilot OTel skill or tool is credited once per trace instead of once per chat span, so a multi-span trace no longer multiplies its cost and call count in the skill and tool breakdown. The daily cache's carried-remainder row now carries a token shortfall alongside the cost and call remainder, so per-model token sums reconcile to the day total the way cost and calls already did. And Bedrock provisioned-model and custom-model ARNs are recognised as unpriced Bedrock usage instead of being hidden as local inference. Grand totals are unchanged, verified leaf by leaf against a copy of the real local usage cache. (#1489)
- Copilot skills and shell commands are extracted, and their cost lands in the right period. Structured skill calls are read from VS Code chatSessions and the OTel spans, bash-style tool calls emit real command names instead of an always-empty shell list, and the original user prompt is taken from the message text rather than the system-heavy rendered text, so prompt attribution stops drifting. Stale Copilot caches and menu bar snapshots are invalidated, so the corrected figures are scoped by period rather than served from a cache that predates them. Fixes #1479, #1494. (#1480, #1495) Thanks @ksp2000.
- A Claude Team seat is labelled Team Premium, not Max 5x. The plan label was derived from the rate-limit tier alone, and a Team Premium seat carries the default_claude_max_5x tier, so the tier scan hit max first and every surface called it Max 5x. The credential file's subscriptionType is the primary signal now and the tier only supplies the detail, applied in all four places that compute the label; a credential file without the field falls back to the existing tier-only rule, so nothing changes for older files. (#1492) Thanks @Swizzy.

## Fixed (cont. 19)

- A Warp database macOS will not let CodeBurn open no longer freezes the whole run. Warp keeps its SQLite file inside a Group Container, which macOS puts behind Full Disk Access. Without that permission, and with no way to show the prompt, the open never returns: codeburn status printed nothing at all, and the resident serve process the desktop and menubar talk to hung with it, so every surface went blank with no error. Any database under ~/Library/Group Containers is now opened first in a short-lived child process that can be killed; if that child does not come back within three seconds, or is refused, the database is skipped, one line on stderr says so and names Full Disk Access as the fix, and Warp is reported as a provider whose discovery failed rather than one with no sessions, so the rest of the run keeps its own numbers. The check is remembered for a minute, so the resident process does not repeat it per request and granting access is picked up on the next refresh without a restart. (#1481)
- A blocked Warp read no longer freezes the resident serve process every minute, and a locked Grok Bot database no longer hangs its quota reader. The Full Disk Access probe ran synchronously on the serve request thread, so a denial cost about six seconds of every sixty; the recurring re-probe returns the last known verdict instantly now and refreshes off the request path, measured at about one millisecond. A probe child that cannot start on a Group Container path fails closed, with Warp skipped and the grant-access notice shown, rather than opening the file and wedging again. The desktop Grok Bot quota reader opened Cursor's database with no busy timeout, so a Cursor write lock could hang it; it waits the lock out with the same timeout the CLI uses. (#1487)
