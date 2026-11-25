---
title: "The Real Cost of Vibe Coding"
category: general
audience: agent
tags: ["codeburn-site"]
source_url: https://codeburn.app/blog/the-real-cost-of-vibe-coding
last_reviewed: 2026-11-25
verified_against: "codeburn.app non-docs snapshot 2026-10-12"
task: "Use The Real Cost of Vibe Coding."
relates_to:
  - by-subject/codeburn-site/general/codeburn-site-blog-the-real-cost-of-vibe-coding-2.md
---

# The Real Cost of Vibe Coding

> Source: https://codeburn.app/blog/the-real-cost-of-vibe-coding · Verified against: codeburn.app non-docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use The Real Cost of Vibe Coding.

"Just keep iterating until it works" feels free while you do it. The surprising part is what actually drives the bill.

One night I spent $424 on a single debugging session. Fifty-nine rounds of paste-the-error, get-a-fix, watch-it-break-differently, paste-the-error. I never stopped to read the code. I just kept feeding the model the latest failure and hoping the next answer would be the one. It was not. I closed the laptop with nothing shipped and a bill that could have bought a decent dinner for four.

That is vibe coding. Not the good kind, where you let the model draft something and then shape it. The bad kind, where iteration replaces thinking. And it has a cost most people never see, because the cost does not show up until the invoice does.

## The thing I got wrong about retries

I assumed the expense scaled with how many times I retried. More rounds, more money. Then I looked at two of my most expensive runs side by side, and the numbers said something stranger.

- One session: $884 over 263 retries. That works out to $3.36 per retry.
- Another: $397 over 600 retries. That is $0.66 per retry.

More than twice as many retries, and it cost less than half as much. If retries were the driver, that makes no sense. So what was different?

Context. The $884 session was dragging about 40 million tokens of input and cache into every single round. The $397 one carried around 15 million. Each retry re-sends the whole conversation so far, so the price of a retry is set by how much you are hauling along with it, not by the fact that you hit enter again.

That reframes the whole problem. The retry tax is really a context tax. A loop that re-sends a giant pile of files and failed attempts on every round is expensive whether it runs 50 times or 500. A loop that keeps its context small stays cheap even if it runs forever. Cutting the number of retries helps. Cutting the size of each one helps far more.

(Two of my dramatic examples here were actually an automated eval harness, not me typing. I am being upfront about that. But the mechanic is identical, and my human sessions, the $424 one above, show the same shape at smaller scale. An agent looping on bloated context is the purest, most expensive form of vibe coding there is. And to be clear on the dollars: these are tokens priced at public API rates, real money if you pay per token, the equivalent value of what you burned if you are on a flat subscription.)

## Why the loop does not converge

There is a deeper reason these sessions run long. AI models are not debuggers. When you paste an error, the model does not narrow down a root cause. It generates a plausible fix. If that fix creates a new error, it generates another plausible fix. Nothing tracks what has already been tried, so the model can and does suggest the same fix it offered thirty rounds ago.

A 263-retry session is not 263 steps toward a solution. It is closer to a random walk where every step has a price tag. Mine cost $884, and I cannot point to what it produced.
