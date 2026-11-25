---
title: "Grok Bot: Quirks"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grokbot.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use Grok Bot: Quirks."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-providers-grokbot-2.md
---

# Grok Bot

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/providers/grokbot.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use Grok Bot: Quirks.

## Quirks

- Two xAI products, two providers. grok is the Grok Build CLI under ~/.grok; grokbot is this desktop app. They share nothing but a vendor.
- Bots message each other. A message with fromAgent is another bot's output arriving here. It is counted as input, because the receiving bot had to read it, and it is not treated as a human turn.
- ~/.grokbot/inference-router-transcript.json is written by a third-party reconstruction of app version 0.18, not by the shipped app. It is ignored.
