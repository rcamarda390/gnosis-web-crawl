---
title: "Cursor: Automatic sync (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Cursor: Automatic sync (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-2.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-4.md
---

# Cursor

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Cursor: Automatic sync (cont. 1).

## Automatic sync (cont. 1)

- Source and account tags. Synced events and coverage ranges carry source: "sync" and account, a short hash of the token subject (never the subject itself), and are kept apart from manual imports and from other accounts. A sync replaces only its own account's synced events from its window start on (a row Cursor changed that day is replaced, not doubled); manually imported events and other accounts' events are never replaced. A manual import of a row a sync stored first turns it into a manual row. Manual coverage wins inside its range: a sync skips every row dated there, so a row Cursor later revised is not priced twice, and the sync fills everything outside it. After a sign-in to another account, the earlier account's usage stays, and the new account's window starts after the earlier coverage ends, so no stretch of local usage is replaced by two accounts.
- History. The store is never pruned by age, is outside the cache sweep and version bumps, and is written atomically (temp file and rename). Only import cursor --remove deletes it. Days the daily cache has sealed keep their synced figures even when a later sync fails or the store goes missing.
- Failures. No token or a token expiring within 60s makes no request. 401/403 backs off 6 hours or until the token changes, 429 for Retry-After (60s minimum, 300s default), and three failed requests in a row back off 6 hours; a success resets the count. A 5xx, a network error or a body that is not the export leaves the store untouched. State (lastAttemptAt, nextAttemptAt, lastSuccessAt, backoffUntil, failures, lastError, account, through, keychainConsentAt) is in imports/cursor-sync.v1.json beside the store, so an attempt never moves the store's mtime.

## Automatic sync (cont. 2)

- Encrypted session (Cursor 3.27). Cursor can store its access token as cursor-safe-storage:v1: ciphertext, which CodeBurn opens on macOS with the Cursor Safe Storage keychain item through /usr/bin/security. The first unlock happens only when you ask: run codeburn import cursor --sync for the sync, or click Retry or Reconnect on the menu bar's Cursor quota. macOS then asks for your login password, and Always Allow lets /usr/bin/security read that item without asking from then on.
- After the first unlock. The hourly sync and the menu bar's quota refresh read the item again in the background, silently once you chose Always Allow, and status never reads it. A Deny stops background attempts until the next command or click. codeburn quota asks on every run, as it does for Claude. Windows and Linux cannot open the session yet and say so.
- Off switch. "cursorSync": false in ~/.config/codeburn/config.json, or CODEBURN_CURSOR_SYNC=0.
- In the apps. status --format menubar-json carries a cursorSync block (enabled, state of ok, syncing-never, error, off or no-login, lastSuccessAt, and on a failure an errorCode of login, network, export or locked with a fixed error message), read from the sidecar, the config and the Cursor app's login without syncing. It is absent when Cursor is not signed in on this machine and has never synced, and it never carries the token, the account or server text. With the Cursor provider selected, the desktop overview, the macOS menu bar and the Windows tray show one line under the total: "Synced from cursor.com 12 min ago", or the error in a muted warning colour. The switch is Sync Cursor usage from cursor.com: Settings → Providers → Cursor on the desktop, Settings → Cursor on macOS and Windows. It writes the cursorSync key above; while CODEBURN_CURSOR_SYNC=0 is set, the switch is disabled and says so.
