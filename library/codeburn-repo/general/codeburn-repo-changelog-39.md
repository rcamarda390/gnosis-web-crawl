---
title: "Changelog: Fixed (menubar) (cont. 5)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (menubar) (cont. 5)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-38.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-40.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (menubar) (cont. 5).

## Fixed (menubar) (cont. 5)

- Finding live Kimi Code sessions no longer walks the whole session store. The scan recursed through <root>/sessions looking for wire.jsonl, so every blob and file-history entry an agent had ever written was listed to find the wire files among them, about 18,000 entries for 2,000 wires, and roughly 250ms on every payload build. It now walks only the levels the layout actually uses (work dir, session, agent) and stats wire.jsonl there, which is about 23ms on the same store. A decoy wire.jsonl buried in blobs/ or file-history/ was also being reported as a session of its own, and no longer is; a missing store is still silent. (#1382)
- The pointing-hand cursor no longer sticks after a session row disappears under it. The Capacity Dock's click-to-raise rows pushed the cursor on hover and popped it on exit, but a row that vanishes while hovered, because the session leaves the ten-minute window or the dock hides, never fires an exit, so the pushed cursor stayed on system-wide until something else replaced it. The row now pops what it pushed on the way out. Clicking such a row could also raise the wrong terminal: Claude Code writes a fresh ~/.claude/sessions/<pid>.json on every resume and never removes the old one, so several files name the same session and the first one the directory happened to list was taken. The newest is now taken instead, and if its pid fails the recycled-pid guard the row stays inert rather than falling back to a stale file. (#1382)

## Fixed (menubar) (cont. 6)

- The menu bar's status-item recovery retries all fire on a persistent menu bar. The loop that re-places a parked status item gated on the menu bar being able to hide, which is never true when the bar is persistent, so one retry fired, the other two never ran, and the loop woke every 250ms for the rest of its two-minute window, about 477 no-op wakeups per launch. The gate arms only when the bar can actually hide: a persistent bar gets its three retries about 800ms apart and the loop ends in about 2.4 seconds, and an auto-hiding bar is unchanged. This does not by itself close #1148, whose remaining cause is system-side status-item state. (#1461)
- The Capacity Dock glance popover is sized and padded in every state. The reconnect and disconnected blocks fell through an unpadded branch and ran to the panel edge, the action button sat in the corner with no inset, and a worst-case height reserve parked about 40pt of dead space above it. Every state goes through the padded notice section with the dock's 16pt inset now, the connection block is measured from the strings it actually wraps, the Today amount and its token column share a baseline, the action row has its own top gap and bottom inset, and a plan label that only repeats the provider name is dropped while a real plan such as Max 20x still shows. Reconnect drops from 269 to 259pt and the no-quota card from 186 to 122pt, with every state rendered in both locales without clipping. (#1470)
- The Capacity Dock's reconnect text stops clipping at the smallest dock scale. It was drawn at a fixed size while its reserved height scaled with the dock, so at the 0.9 minimum it ran out of room; the text scales with the dock and the reserve is measured at the scaled font. (#1490)
