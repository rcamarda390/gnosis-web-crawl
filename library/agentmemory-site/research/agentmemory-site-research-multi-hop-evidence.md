---
title: "What fits in 200 tokens of evidence?"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/multi-hop-evidence
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use What fits in 200 tokens of evidence?."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence-2.md
---

# What fits in 200 tokens of evidence?

> Source: https://www.agent-memory.dev/research/multi-hop-evidence · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use What fits in 200 tokens of evidence?.

AgentMemory fit every supporting sentence into 200 tokens for 369 of 450 HotpotQA questions. On 93 of those questions, both models still missed the answer.

On this page

1. [Six more complete excerpts](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
2. [What the readers got right](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
3. [What a smaller model costs](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
4. [Two tokens at the start of a reply](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
5. [Where the comparison results split](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
6. [Reproduce this](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
7. [References](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)
8. [Cite this article](by-subject/agentmemory-site/research/agentmemory-site-research-multi-hop-evidence.md)

Imagine asking which of two writers was born first. A search can find both biographies and still leave a model guessing. If one excerpt spends its last line on a book title instead of a birth date, the answer has slipped out of the prompt.

We held the search results fixed and changed which sentences AgentMemory kept. Each version got the same five passages per question. We counted a success only when the excerpt included every sentence marked as evidence by HotpotQA. We used the Qwen3 0.6B tokenizer to count the evidence, including headings and separators. The question and instructions were extra.[\[1\] ](https://www.agent-memory.dev/research/multi-hop-evidence#ref-1)

## [Six more complete excerpts](https://www.agent-memory.dev/research/multi-hop-evidence\#six-more-complete-excerpts)

The revised selector gives more weight to the property the question asks about, keeps punctuation inside known titles and discounts repeated sources. At 200 tokens, it recovered 12 questions and lost six. At 128 tokens, the losses outnumbered the gains.[\[2\] ](https://www.agent-memory.dev/research/multi-hop-evidence#ref-2)

| Tokens | Before | After | Gained | Lost |
| --- | --- | --- | --- | --- |
| 128 | 279 | 277 | 7 | 9 |
| 200 | 363 | 369 | 12 | 6 |
| 400 | 418 | 420 | 3 | 1 |

Complete evidence on 450 questions. Gained and lost count questions that changed sides.

Of the 81 incomplete excerpts at 200 tokens, 16 lacked a required sentence in the original five passages. That left 65 cases where we had the evidence and dropped some of it. Giving the selector 400 tokens restored complete evidence on 51 of the 81.

## [What the readers got right](https://www.agent-memory.dev/research/multi-hop-evidence\#what-the-readers-got-right)

We gave both models the 200-token excerpts. We also changed the instructions for questions with “or” to ask the reader to compare the options and preserve names. We scored answers against the reference text after normalizing case, punctuation, articles and whitespace.[\[3\] ](https://www.agent-memory.dev/research/multi-hop-evidence#ref-3)

| Reader | Before | Selector only | Instructions only | Both |
| --- | --- | --- | --- | --- |
| GPT-6.3 Astra | 277 | 277 | 276 | 278 |
| Claude Fable 5.2 | 286 | 290 | 289 | 292 |

Exact answers out of 450 with each change in isolation and together.

GPT gained one exact answer and Claude gained six. The paired 95% confidence intervals for both changes include zero. On 150 questions both readers missed the answer. In 93 of those cases the excerpt already included every supporting sentence. Adding more text alone may do little for these questions.
