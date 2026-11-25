---
title: "Changelog: Fixed (cont. 2)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (cont. 2)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-3.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-5.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (cont. 2).

## Fixed (cont. 2)

- Claude Code subagent messages from before version 2.1.307 get an estimated output. Those versions recorded only the first streamed chunk's output count, about 10 tokens, for subagent messages. Output is now estimated from the message content when that is higher, and those dollars carry the ~. Output and cost only go up, and settled days re-derive once after the update.
- Claude plan labels cover every Max multiplier and Ultra. Any multiplier other than 5x and 20x read "Max 5x"; now max_10x reads "Max 10x", an Ultra tier reads "Ultra", and an unknown tier shows its own name. Same in the CLI, desktop, menu bar and Windows tray.
- A Claude login in a non-default config directory reads as connected on macOS. Claude Code keeps that login in its own Keychain item, which codeburn quota, the desktop app and the VS Code extension now read for CLAUDE_CONFIG_DIRS, CLAUDE_CONFIG_DIR and the configured directories. An expired credential file no longer hides a live Keychain login.
- Cursor 3.27 sessions connect again. Cursor 3.27 encrypts its app session, which CodeBurn read as an expired login. It is now unlocked with the Cursor Safe Storage Keychain item, and when that item cannot be read CodeBurn says so instead of asking you to sign in again. Closes #1801. Thanks @avs-io.
- A Cursor message copied into several conversations is counted once. On one machine local Cursor calls went from 1,680 to 1,438. Synced imports already hid most copies, so most users see a smaller change.
- Antigravity CLI sessions belong to their workspace. They were all filed under one antigravity-cli project; each now goes to the repository it ran in, also for sync push --attribution. Closes #1840. Thanks @aaronbronow.
- Antigravity sessions read the first prompt, so turns classify as Coding or Exploration instead of Conversation, the sessions list shows the task, and PR links in the prompt are found. Closes #1792. Thanks @dcaldr.

## Fixed (cont. 3)

- Hermes helper-model usage is counted. Compression, title, vision and other helper calls were recorded only outside the session totals and were missing. They now add tokens and cost to their session, without adding turns.
- Optimize prices each finding from the calls it points at. Findings used one blended rate close to the cache-read price, so MCP schema findings were about ten times too low ($6.83 against $63.90 over 30 days on one machine). Sessions are now priced at their own model's rates, and low-worth sessions at their real cost. codeburn act report and the desktop "Saved by fixes" line price realized savings the same way; fixes applied before the update keep their old baseline.
- Optimize's read/edit ratio ignores new-file writes, so setups where agents write reports no longer get a false "edits more than it reads" finding.
- Menu bar quota alerts fire once per window. Claude's reset time jitters by a second or two, which could re-arm the 80% and 100% alerts inside one window.
- The Windows tray finds a working CLI when the desktop app's launcher is broken, trying PATH, Volta and npm installs in turn and listing every path it tried when none works. The desktop app no longer overwrites a CODEBURN_BIN you set.
- The Windows Capacity Dock keeps its saved provider when a quota refresh misses one, instead of replacing it with whichever provider answered. Thanks @Brandin.
- The terminal dashboard keeps provider totals through the background refresh; a provider-filtered headline could drop to zero. Closes #1769. Thanks @ozymandiashh.
- The session drawer says a turn touching several PRs is split evenly between them, which is what it does.
- Pricing no longer crosses a model version boundary. A model with no price of its own is not priced from a different version. Droid versions are kept, Qwen cached tokens are counted once, and Hermes reasoning tokens are counted once. The long-context tier shows in the session why view.
