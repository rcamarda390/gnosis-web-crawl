---
title: "codeburn sync: FAQ (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use codeburn sync: FAQ (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-readme.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-readme-3.md
---

# codeburn sync

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/README.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use codeburn sync: FAQ (cont. 1).

## FAQ (cont. 1)

Q: Why didn't my old Copilot sessions resync with the new per-request breakdown?
A: On purpose. A Copilot session's input/cache can leave your machine in one of two shapes — as one session.shutdown rollup span per (session, model), or reconciled into one span per API request plus a residual for whatever the rows don't cover. They describe the same tokens, so the receiver must never hold both, and a usage span cannot be retracted once the append-once ledger has sent it. Whichever shape a session was first synced in, it stays in; the other is frozen for that session permanently. That runs in both directions: a session synced by a pre-store version keeps its rollup and never sends rows, and a session synced as rows never sends a rollup later — which matters because at the 90-day durable age-out the cached rows are pruned and the rollup starts serving again under a key that was never sent. Growth within the shape a session already uses is unaffected, and per-turn output spans are never frozen. --dry-run reports the frozen count. codeburn sync reset --confirm clears the local ledger and re-pushes everything under the new breakdown — only do that if the receiver's copy is cleared too, or you get exactly the doubling this avoids.

Q: What if I'm offline for a week?
A: Next push catches up. The default window is 7 days; use --since 30d or --since all (up to 6 months) for longer gaps. A push runs to completion regardless of size — server rate limits (429) are waited out automatically.

Q: Can my admin see my prompts?
A: No. Prompts are never included in the payload. The server sees token counts, costs, conservatively sanitized provider/model/tool identifiers, and an optional project basename only when CodeBurn has trusted cwd provenance.

Q: How do I stop syncing?
A: codeburn sync logout removes everything. Or just stop running push.
