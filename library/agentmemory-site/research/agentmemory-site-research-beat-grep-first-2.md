---
title: "Beat grep first: Where agentmemory wins"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/beat-grep-first
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Beat grep first: Where agentmemory wins."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first-3.md
---

# Beat grep first

> Source: https://www.agent-memory.dev/research/beat-grep-first · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Beat grep first: Where agentmemory wins.

## [Where agentmemory wins](https://www.agent-memory.dev/research/beat-grep-first\#where-agentmemory-wins)

The larger test is LongMemEval-S: 500 questions, each with its own haystack of chat sessions, 470 of them answerable. We index each haystack with agentmemory's production BM25 index and with a grep baseline, and count a question as solved only when every session that holds part of the answer is in the top five. We call that strict recall-all@5[\[2\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-2).

Strict recall-all@5 on LongMemEval-S

- Grep, all questions72.1% (339/470)
- agentmemory, all questions84.7% (398/470)
- Grep, multi-session52.9% (64/121)
- agentmemory, multi-session71.1% (86/121)
- Grep, preference46.7% (14/30)
- agentmemory, preference83.3% (25/30)

470 answerable questions, top 5 distinct sessions, every gold session required. agentmemory 0.9.31 BM25 component against a token-overlap grep baseline over identical inputs. From the 2026-10-28 retrieval report.

| Question type | Answerable | agentmemory | Grep |
| --- | --- | --- | --- |
| Single-session user | 64 | 63 (98.4%) | 60 (93.8%) |
| Single-session assistant | 56 | 55 (98.2%) | 50 (89.3%) |
| Single-session preference | 30 | 25 (83.3%) | 14 (46.7%) |
| Knowledge update | 72 | 70 (97.2%) | 66 (91.7%) |
| Temporal reasoning | 127 | 99 (78.0%) | 85 (66.9%) |
| Multi-session | 121 | 86 (71.1%) | 64 (52.9%) |

Strict successes by LongMemEval question type

The gap is widest where grep has the least to grip. A stated preference is rarely phrased the way it is later asked about, and a multi-session answer needs every piece, not the one session that shares the most words with the question. agentmemory solved 25 of 30 preference questions to grep's 14, and 86 of 121 multi-session questions to grep's 64. On single-session questions both are near the ceiling.

## [Where it does not](https://www.agent-memory.dev/research/beat-grep-first\#where-it-does-not)

Coding sessions are full of exact identifiers, and on those grep is hard to beat. On coding-agent-life-v1, our 15-question fixture of fictional Claude Code sessions on a Rust CLI, grep solved 15 of 15 and the BM25 component solved 14 of 15 in the October run[\[2\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-2). In May, the full hybrid path through the running server found every gold session where grep missed one, on a temporal question about what shipped on a given day[\[3\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-3). The fixture is saturated: it catches regressions but cannot rank systems.

The grep baseline also caught a bug. In early October, BM25 solved 309 of 470 LongMemEval questions, fewer than grep's 339. The cause was prefix scoring: every vocabulary expansion of a query term added to the score, so a query for redis ranked a document full of redistool, redisproxy and rediscache above one that said redis once. Each term now counts only its strongest prefix match. That recovered 92 questions and lost 3, for 398 of 470[\[4\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-4). Without the dumb baseline next to it, the ranking bug would have looked like a hard benchmark.

LongMemEval-S strict recall-all@5, before and after the prefix fix

- agentmemory before the fix65.7% (309/470)
- Grep72.1% (339/470)
- agentmemory after the fix84.7% (398/470)

Same 470 answerable questions and inputs. The fix changed how prefix matches add to a term's score. From the 2026-10-09 evaluation baseline.
