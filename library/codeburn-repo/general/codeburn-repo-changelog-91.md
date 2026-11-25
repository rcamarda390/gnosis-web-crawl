---
title: "Changelog: Fixed (CLI)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use Changelog: Fixed (CLI)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-changelog.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-90.md
  - by-subject/codeburn-repo/general/codeburn-repo-changelog-92.md
---

# Changelog

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/CHANGELOG.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use Changelog: Fixed (CLI).

## Fixed (CLI)

- Cursor sessions break down by project, not one row called "cursor".
  Cursor's chat history sat under a single dashboard row labeled cursor
  because the provider had no way to attribute bubbles to a workspace.
  The fix walks ~/Library/Application Support/Cursor/User/workspaceStorage/*
  for each workspace's workspace.json (folder URI) and
  composer.composerData (the composer ids opened in that workspace),
  then joins those composer ids against the global bubbles. Each
  workspace becomes its own project row, sanitized into the same slug
  shape Claude uses (e.g. -Users-you-myproject); composers that have
  no workspace mapping (multi-root workspaces, "no folder open"
  sessions, deleted workspaces) remain under a catch-all cursor row.
  As part of this the cursor parser now derives sessionId from the
  bubble row key (bubbleId:<composerId>:<bubbleUuid>) instead of the
  empty conversationId JSON field, which was always falling back to
  'unknown'. Cursor result cache version bumped to 3 to invalidate
  prior caches that recorded the old session id. Closes the per-project
  half of #196.
- Cursor cost shown for every model, not just Auto. Cursor emits model
  names in a claude-<dot-version>-<tier> shape (claude-4.6-sonnet,
  claude-4.5-opus, claude-4.5-opus-high-thinking, etc.) plus its own
  composer-1 house model, none of which match the canonical LiteLLM
  pricing keys (claude-sonnet-4-6, claude-opus-4-5). The alias map in
  src/models.ts filled some of these in v0.9.4 but missed the plain
  no-suffix forms (claude-4.5-opus, claude-4.5-sonnet,
  claude-4.6-opus), the haiku tier, the forward-looking 4.7 variant,
  and composer-1. The dashboard rendered $0 for sessions that used any
  unaliased model. Visible to users in #159 even after the v0.9.4 fix.
  Every Cursor variant in src/providers/cursor.ts:modelDisplayNames
  now has an alias and a regression test asserting non-zero pricing
  resolution. Closes #159.

## Fixed (CLI) (cont. 1)

- Activity classifier no longer mislabels feature work as debugging.
  Messages like "add error handling", "create an issue tracker", or
  "implement the 404 page" used to land in the Debugging bucket because
  the classifier checked the debug-keyword regex (which matches error,
  issue, 404) before the feature regex. Now the keyword that appears
  earliest in the user message wins, so "add" beats "error", "create"
  beats "issue", etc. A real bug report ("login is broken, traceback
  below") still classifies as debugging because the debug word leads.
  Fixes the activity-misattribution half of #196.

## Changed (CLI)

- optimize suggestions now declare their destination. Every paste-style
  fix carries an explicit destination — claude-md (permanent project rule),
  session-opener (one-time paste at the start of a future session),
  prompt (one-time ask in the current chat), or shell-config (append to
  ~/.zshrc / ~/.bashrc). Output renders a clearly-labeled section header
  per destination so users no longer accidentally bake one-time session
  openers into their CLAUDE.md as permanent rules. Closes #277.
