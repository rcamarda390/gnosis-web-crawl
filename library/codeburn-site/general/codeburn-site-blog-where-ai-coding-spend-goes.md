---
title: "Less Than Half My AI Coding Spend Is Actually Writing Code"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/where-ai-coding-spend-goes
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use Less Than Half My AI Coding Spend Is Actually Writing Code."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-where-ai-coding-spend-goes-2.md
---

# Less Than Half My AI Coding Spend Is Actually Writing Code

> Source: https://codeburn.app/blog/where-ai-coding-spend-goes · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Less Than Half My AI Coding Spend Is Actually Writing Code.

A real-data breakdown of where the money actually goes. Measured, not estimated.

Over the last 30 days I spent $7,890 across 105,718 AI coding API calls. I assumed most of that was the models writing code. It was not. Only 47.9% of my spend went to actually producing code. The rest went to exploring codebases, debugging, delegating to subagents, and plain back-and-forth conversation.

I only know this because I built a tool to measure it. CodeBurn is a CLI that reads your AI coding session data directly from disk and classifies every API call into one of 13 task categories. No API keys, no wrappers, no data leaving your machine. The classification is fully deterministic, based on tool-usage patterns and message content rather than an LLM, so the numbers are reproducible. Every call is priced at public API rates, so these dollar figures are real money if you pay per token, or the equivalent value of what you burned if you are on a flat subscription.

Here is where the money actually went:

| Task category | Cost | % of spend |
| --- | --- | --- |
| Coding | $3,781 | 47.9% |
| Exploration | $876 | 11.1% |
| Delegation | $765 | 9.7% |
| Debugging | $695 | 8.8% |
| Feature Dev | $654 | 8.3% |
| Conversation | $462 | 5.9% |
| Brainstorming | $294 | 3.7% |
| Testing | $168 | 2.1% |
| Refactoring | $132 | 1.7% |
| Git Ops | $34 | 0.4% |
| Build/Deploy | $21 | 0.3% |
| Planning | $4 | <0.1% |
| General | $4 | <0.1% |
| Total | $7,890 | 100% |

Coding is the single largest bucket, but it is still less than half. If you group everything that produces code (Coding, Feature Dev, Refactoring, and Testing) you get about 60%. Which means roughly 40% of my spend was the model thinking, not typing: reading files, reasoning about the problem, talking through approaches, and chasing bugs.

## Less Than Half My AI Coding Spend Is Actually Writing Code (continued 1)

That is not waste. Exploration and debugging are real work. But it reframes what I am paying for. I was not buying a code generator. I was buying a collaborator that spends most of its budget understanding the problem before it writes a line.

```
npx codeburn@latest
```

The rest of this post walks through how CodeBurn produces numbers like these, using real screenshots from the same workflow.

## The Dashboard

Run codeburn with no arguments and you get an interactive TUI dashboard. It loads the last 7 days by default. Arrow keys switch between Today, 7 Days, 30 Days, This Month, and 6 Months.

CodeBurn interactive dashboard showing daily cost, projects, models, activity breakdown, core tools, and shell commandsCodeBurn interactive dashboard showing daily cost, projects, models, activity breakdown, core tools, and shell commands

Everything is on one screen. Top row: total cost, number of API calls, sessions, and cache hit rate. Below that: daily cost chart, per-project breakdown with average cost-per-session, activity categories with one-shot rates, model usage, core tool distribution, and the exact shell commands your AI ran.

The activity panel is where it gets interesting. CodeBurn classifies every API call into 13 task categories based on tool usage patterns and message keywords. Coding, Conversation, Feature Dev, Exploration, Debugging, Refactoring, Testing, Delegation, Git Ops, Build/Deploy, Brainstorming, Planning, and General. The classification is fully deterministic. No LLM calls.

In the screenshot above, Coding accounts for $19.08 across 38 turns with an 88% one-shot rate. Conversation is $3.29 across 24 turns. That ratio matters. If Conversation consistently dominates your spend, you are paying for chat, not output.
