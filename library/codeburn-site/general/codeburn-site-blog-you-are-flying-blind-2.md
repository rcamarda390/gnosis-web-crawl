---
title: "You Are Flying Blind on AI Coding Costs: What mine looked like"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/you-are-flying-blind
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use You Are Flying Blind on AI Coding Costs: What mine looked like."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-you-are-flying-blind.md
---

# You Are Flying Blind on AI Coding Costs

> Source: https://codeburn.app/blog/you-are-flying-blind · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use You Are Flying Blind on AI Coding Costs: What mine looked like.

## What mine looked like

Here is one recent 30-day window from my own usage across several tools, priced at public API rates (real money on metered billing, the equivalent value on a flat subscription):

- About $6,400 across 73,000 API calls and 12,000 sessions.
- A 96.4 percent cache hit rate. Healthy, but at this volume even a two-point drop is a few hundred dollars a month.
- My top model accounted for 53 percent of spend on 42 percent of calls, which means each of those calls cost about 1.5 times the average. Worth knowing before I route more work to it.

None of that is visible on a billing page. I got it by reading the session data that was already sitting on my disk and doing the math.

## The data is already on your machine

Here is the part that makes this tractable, and a little sensitive. Your AI coding sessions contain your code, your prompts, and your project names. Claude Code stores transcripts in ~/.claude. Cursor keeps a SQLite database. Codex writes to its own local store. The raw material for full cost visibility is already there.

Which is also why I would be wary of any cost tool that uploads this data to a server to analyze it. You should not have to hand over your code and prompts to find out what you spent. A tool that reads those files locally and prices them with public rate data can answer every one of the questions above without anything leaving your laptop.

That is the approach I took with [CodeBurn](https://github.com/getagentseal/codeburn). It is an open-source CLI that reads your local session data, prices each call, and breaks your spend down by project, model, activity, and cache rate. One command, nothing uploaded:

```
npx codeburn
```

Whether you use that or build your own, the point stands on its own. You would not run a production service with no monitoring and a monthly invoice as your only signal. A metered AI coding workflow deserves the same instrument panel. The bill tells you that you spent. It is worth knowing where.
