---
title: "Cursor Agent: When fixing a bug here"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor-agent.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Cursor Agent: When fixing a bug here."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-cursor-agent.md
---

# Cursor Agent

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/cursor-agent.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Cursor Agent: When fixing a bug here.

## When fixing a bug here

1. Check which format the failing transcript uses before opening a fix.
2. For text-format bugs, copy the redacted transcript verbatim into tests/fixtures/cursor-agent/ so the regex change can be regression-tested.
3. If the bug is "wrong project", look at cursor-agent.ts:46-50 and whether a conversation_summaries row exists for the conversation.
