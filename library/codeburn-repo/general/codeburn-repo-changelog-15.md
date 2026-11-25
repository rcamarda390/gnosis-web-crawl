---
title: "Changelog: Added (macOS)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Added (macOS)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-14.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-16.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Added (macOS).

## Added (macOS)

- The menubar acts on a Capacity Dock change made from outside it, and can be asked to quit or uninstall itself. The desktop app's new Menu bar card turns the rail on and off by writing the menubar's own preference from another process. UserDefaults.didChangeNotification never carries a write made outside the process, so the rail sat where it was until the next launch; the dock now watches its one key with KVO, which cfprefsd does deliver across processes, and the rail appears or goes within a second. The app also answers one new key with a quit, and with an uninstall that first unregisters its login item: SMAppService speaks only for the app that calls it, so no other process can drop that registration on its behalf. Both clear the key before acting, so a command that outlives the process cannot quit the next launch. Nothing else reads the key, and a build that does not know it is simply signalled instead. (#1485, #1511)
- Clicking a live session in the Capacity Dock card raises the terminal it is running in. The row's process is found from Claude Code's own ~/.claude/sessions/<pid>.json or, for Kimi Code, from the one kimi working in the session's directory, and the process tree is walked up to the application that owns it: Terminal.app and iTerm2 get the exact tab selected by tty, every other terminal is brought to the front. A row whose process cannot be found stays inert, with no pointer change and no tooltip. (#1363)

## Added (macOS) (cont. 1)

- Only one copy of the menu bar app runs, however many ways it was launched. A second launch retires the copy already running instead of stacking a second Capacity Dock on the screen edge. Which copy stays is decided by the start time the kernel reports for each process, so both sides rank each other off the same number: the newest start wins and a process id only breaks an exact tie. A copy whose start time the kernel will not report is left out of the comparison altogether, neither retired nor able to retire anything, so the worst case is two menu bars you can see and close, and never none. A copy that ignores the polite quit is forced out a few seconds later, and --keep-both opts one launch out. (#1359, #1511)
- The menubar tells you when a quota window crosses 80% and again when it hits its limit. Every connected provider's windows, the same list the menu-bar flame and the popover warning row are built from, are checked on the quota refresh that already runs, with no new polling: crossing 80% posts Claude · Weekly at 80%, reaching the limit posts Claude · Weekly limit reached. Each fires once per window per cycle, a window that hits its limit without ever having been seen at 80% posts only the limit notice, and the cycle's reset instant is part of the identity, so the next cycle re-arms both while an absent or failed fetch keeps what was already announced. The fired set is persisted, so a relaunch does not repeat a crossing. Notification authorization is requested on the first real crossing and never at launch. Settings → Notifications gains a switch, on by default. (#1361)
