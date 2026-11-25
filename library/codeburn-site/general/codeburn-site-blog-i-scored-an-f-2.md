---
title: "I Scored an F on My Own AI Coding Audit: What was actually worth fixing"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/i-scored-an-f
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use I Scored an F on My Own AI Coding Audit: What was actually worth fixing."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-i-scored-an-f.md
---

# I Scored an F on My Own AI Coding Audit

> Source: https://codeburn.app/blog/i-scored-an-f · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use I Scored an F on My Own AI Coding Audit: What was actually worth fixing.

## What was actually worth fixing

The genuine waste was not in the big dramatic sessions. It was in the quiet $101 bucket: context-heavy sessions. Runs where I had 40 million tokens of input and cache flowing in against a hundred thousand tokens of output. The model was re-reading a mountain of context to produce a molehill of code.

Three changes did most of the work:

1. Start fresh more often. A lot of my context bloat came from extending old sessions. The conversation accumulated files and failed attempts, and every new request dragged all of it along. Starting a new session with only the current goal and the relevant files cut the per-request context sharply.
2. Stop runaway debugging sooner. Both genuinely wasteful sessions followed the same shape: I kept retrying past the point where the model had anything new to offer. Now I treat a string of failed retries as a signal to read the code myself, not to paste the error in again.
3. Scope the MCP servers. One server was loaded into dozens of projects that never called it, adding its schema to every request. Project-scoping it was a 30-second change. It saves almost nothing per session, but across hundreds of sessions it adds up, and it cost nothing to fix.

## Why this is worth your time anyway

You might read all this as a reason to ignore efficiency scores. It is the opposite. The score was wrong about the size of my problem, but it pointed me at the right files. Without it I never would have noticed the context-heavy pattern, because cost is invisible while you work. There is no meter ticking in the corner of your editor. The bill arrives weeks later as one lump sum, with no breakdown.

The value was not the grade. It was being forced to look at my own sessions and ask, one by one, "did I mean to spend this?" Most of the time the answer was yes. A few times it was no, and those few times were worth finding.

If you want to run the same audit on your own usage, it is one command and nothing leaves your machine:

```
npx codeburn optimize
```

Read the findings, then do the part the tool cannot: separate the money you meant to spend from the money you did not. The grade is just where the conversation starts.
