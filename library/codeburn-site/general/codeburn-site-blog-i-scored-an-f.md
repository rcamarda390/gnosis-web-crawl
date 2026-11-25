---
title: "I Scored an F on My Own AI Coding Audit"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/i-scored-an-f
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use I Scored an F on My Own AI Coding Audit."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-i-scored-an-f-2.md
---

# I Scored an F on My Own AI Coding Audit

> Source: https://codeburn.app/blog/i-scored-an-f · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use I Scored an F on My Own AI Coding Audit.

My tool said I was wasting $1,746 a month. Then I looked closer and found out how easy it is to fool yourself with a number.

I build a tool that scores how efficiently you use AI coding assistants. So one afternoon I pointed it at my own last 30 days. I figured I would land somewhere in the B range. I cache aggressively, I reach for Sonnet on simple tasks, I keep my context windows tight.

The grade came back: F. Twenty out of a hundred.

The summary said I had spent about $6,400 across 73,000 API calls, and that roughly $1,746 of it, about 27 percent, was recoverable waste. (Those dollars are tokens priced at public API rates: real money on pay-as-you-go, or the equivalent value of what you used on a flat subscription.) My first reaction was the obvious one. A quarter of my spend, gone to nothing. That is a lot of money.

My second reaction, after I actually read the report, was more useful. Most of that $1,746 was not waste at all. And the gap between those two reactions is the whole point of this post.

## Where the number came from

The $1,746 was not one big leak. It was a stack of findings, and one of them dwarfed the rest:

- 71 "low-worth expensive" sessions: $1,550. Sessions with real spend but weak delivery signals (no commits, lots of retries).
- 348 context-heavy sessions: $101. Sessions where input and cache tokens dwarfed the output.
- 6 high-cost outliers: $92.
- Everything else (re-reading files, an unused MCP server, 41 skills I never invoke, reading build folders): under $5 combined.

So 89 percent of the "waste" was one bucket: those 71 sessions. If that bucket was real, I had a real problem. If it was not, the headline number was fiction. So I opened it.

## The biggest "waste" was an experiment I run on purpose

The five most expensive flagged sessions:

- $884, 263 retries
- $424, 59 retries
- $422, 52 retries
- $397, 600 retries
- $349, 139 retries

Three of those five, including the $884 and the $397, were the same project: a memory-evaluation harness I run as a benchmark. It loops an agent over a large dataset by design. It is supposed to retry. It is supposed to be expensive. It produces no git commits because it is an eval, not a feature. Every signal that made the tool flag it as "low-worth" is exactly what I want that job to do.

That is not waste. That is the experiment. If I deleted those sessions to improve my score, I would be deleting the work.

Once I set the eval harness aside, the "$1,550 of low-worth sessions" shrank to a couple of genuinely runaway debugging sessions, the kind where I kept pasting errors back in at midnight instead of stopping to think. Real waste, worth fixing, but a few hundred dollars, not fifteen.

## The lesson: a score flags candidates, it does not judge them

An automated efficiency score cannot tell the difference between money you meant to spend and money you wasted. It sees a session that cost $884 with 263 retries and no commits, and it flags it. It cannot know that the session was a benchmark doing precisely what benchmarks do.

This is true of every metric that grades you. Code coverage flags untested lines, but some of those lines are trivial getters. A linter flags every rule violation, but some of them are deliberate. The tool surfaces candidates. You decide which ones are real. The moment you treat the headline number as a verdict instead of a starting point, you start optimizing for the score instead of the work.

So the honest version of my result is not "I wasted $1,746." It is "the tool flagged $1,746, I looked, and roughly $1,300 of it was an eval harness I run on purpose. The recoverable part was real but small, and it lived in a different place than the headline pointed."
