---
title: "Agent memory benchmarks: Inside a search"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/benchmarks
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Agent memory benchmarks: Inside a search."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-benchmarks.md
  - by-subject/agentmemory-site/general/agentmemory-site-benchmarks-2.md
  - by-subject/agentmemory-site/general/agentmemory-site-benchmarks-4.md
---

# Agent memory benchmarks

> Source: https://www.agent-memory.dev/benchmarks · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Agent memory benchmarks: Inside a search.

## Inside a search

Each square is a search result, in rank order. Orange marks a source the question needs.

[Original questions ↗](https://huggingface.co/datasets/Jingbiao/ATM-Bench/blob/78e826dc07e97466b2f54443831ef9a83ab8b27c/data/atm-bench/atm-bench.json)

### Find my photos from the university museum in Newcastle.

Local hybrid6/6 at positions 1, 2, 3, 5, 6, 7

Scoped BM255/6 at positions 1, 3, 4, 5, 9

Both methods put a museum photo first. Only hybrid search found all six.

Paraphrased · Question 500f1059

## Methods and earlier runs

How to read and reproduce these results

Four suites measure retrieval. PersonaMem scores answers from a local model. Three pipeline checks use simulated outputs to test execution. Compare methods within the same dataset and question group. These local runs cannot establish a ranking of hosted products.

The download contains aggregate results with the source revision for each run. Open the method under a chart to inspect the runner at that revision. The [evaluation guide](https://github.com/rohitg00/agentmemory/blob/b1bf403b4a255fe4e617e3639e28fa17106edd61/eval/README.md) covers data downloads, local models, setup and commands for all eight suites.

Start in a clean clone with Node.js and Python 3.8+ installed. These commands run hybrid retrieval on ATM-Bench. The first run downloads the pinned dataset and model weights.

```
git fetch origin b478ecfb16b1e51949fb44867e03e95151cec803
git switch --detach FETCH_HEAD
npm install
npm run build
npm run eval:atmbench -- --local-hybrid
```

Each question contributes equally. Finding two out of three sources gives that question 66.67% recall. Finding the only required source gives it 100%.

LongMemEval-S and coding sessions · 28 Oct 2026

This earlier run compared in-process BM25 with a token-overlap baseline in the 0.9.31 development build. It built a fresh index per question and used no answer model. The chart excludes 30 unanswerable questions from the 500 attempted.

LongMemEval-S · 470 answerable questions

398 of 470 questions found every required source in the top 5 results.

single-session-user63 / 64

multi-session86 / 121

single-session-preference25 / 30

temporal-reasoning99 / 127

knowledge-update70 / 72

single-session-assistant55 / 56

all required sources retrieved incomplete

| Adapter | Strict recall-all@5 | Fractional recall@5 | Any-hit@5 |
| --- | --- | --- | --- |
| BM25 component | 84.7% | 91.7% | 96.2% |
| grep baseline | 72.1% | 80.8% | 88.7% |

## Methods and earlier runs (cont. 1)

On the small coding-session fixture, the baseline retrieved complete evidence more often. The table shows how often all required sessions appeared in the first five results.

| Adapter | All@5 | Completed | Failures |
| --- | --- | --- | --- |
| BM25 component | 93.3% | 15/15 | 0 |
| grep baseline | 100.0% | 15/15 | 0 |

The [full report and per-question results](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-10-28-retrieval-evaluation.md) include input hashes and the original methodology. Run these commands from the repository root with dependencies installed.

```
mkdir -p benchmark/data
curl -fL https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_s_cleaned.json -o benchmark/data/longmemeval_s_cleaned.json
shasum -a 256 benchmark/data/longmemeval_s_cleaned.json
```

Expected SHA256 d6f21ea9d60a0d56f34a05b609c79c88a451d2ae03597821ea3d5a9678c3a442

```
npm run eval:longmemeval -- --data benchmark/data/longmemeval_s_cleaned.json --adapters grep,bm25
npm run eval:coding-life -- --adapters grep,bm25
```

Historical experiments and runtime checks
