---
title: "Beat grep first: How we measured"
category: research
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/research/beat-grep-first
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Beat grep first: How we measured."
relates_to:
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first-3.md
  - by-subject/agentmemory-site/research/agentmemory-site-research-beat-grep-first-5.md
---

# Beat grep first

> Source: https://www.agent-memory.dev/research/beat-grep-first · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Beat grep first: How we measured.

## [How we measured](https://www.agent-memory.dev/research/beat-grep-first\#how-we-measured)

LongMemEval-S is the cleaned dataset pinned to revision 98d7416c and checked by SHA256. The loader strips answer labels, replaces session ids with opaque ones and keeps dates. Each question gets a fresh index. The retrieval runs use agentmemory's production BM25 SearchIndex directly, without the server, hooks, compression, vectors or graph, and grep is token overlap over the same sessions. All 1,030 attempts in the October run completed without failures[\[2\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-2). Unanswerable questions are excluded from retrieval scores.

The end-to-end runs use the harness in eval/, with the official LongMemEval reader and judge prompts, and write a manifest and a receipt per question[\[6\] ](https://www.agent-memory.dev/research/beat-grep-first#ref-6). The full run used a smaller reader than the benchmark's default, and the chain-of-note runs used subsets and prompt variants, so none of these are leaderboard scores.

## [Limits](https://www.agent-memory.dev/research/beat-grep-first\#limits)

- LongMemEval is chat memory, not coding memory. Our coding fixture is 15 questions and saturated. A larger coding benchmark built from real agent sessions does not exist yet.
- The LongMemEval data was inspected while diagnosing the prefix bug, so the 398/470 figure is development evidence, not a held-out result.
- No other memory product was run through these harnesses. Nothing here ranks agentmemory against them.
- The token experiment is from v0.6.0 on a 240-observation fixture. It shows the shape of the cost, not what a given session will use.

## [Reproduce this](https://www.agent-memory.dev/research/beat-grep-first\#reproduce-this)

The retrieval numbers need no API key. Download the pinned dataset, check its hash, and run both adapters:

```
git clone https://github.com/rohitg00/agentmemory && cd agentmemory
npm install
mkdir -p benchmark/data
curl -fL https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/98d7416c24c778c2fee6e6f3006e7a073259d48f/longmemeval_s_cleaned.json -o benchmark/data/longmemeval_s_cleaned.json
shasum -a 256 benchmark/data/longmemeval_s_cleaned.json
npm run eval:longmemeval -- --data benchmark/data/longmemeval_s_cleaned.json --adapters grep,bm25
npm run eval:coding-life -- --adapters grep,bm25
```

- [2026-10-28 retrieval report, with receipts](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-10-28-retrieval-evaluation.md)
- [2026-10-09 evaluation baseline and prefix fix](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-10-09-evaluation-baseline.md)
- [PR #1909: end-to-end LongMemEval-S runs](https://github.com/rohitg00/agentmemory/pull/1909)
- [Evaluation guide](https://github.com/rohitg00/agentmemory/blob/main/eval/README.md)

## [References](https://www.agent-memory.dev/research/beat-grep-first\#references)

1. [agentmemory v0.6.0 real embeddings evaluation, benchmark/REAL-EMBEDDINGS.md](https://github.com/rohitg00/agentmemory/blob/main/benchmark/REAL-EMBEDDINGS.md)
2. [Retrieval evaluation, 2026-10-28](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-10-28-retrieval-evaluation.md)
3. [coding-agent-life-v1, 2026-05-20](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-05-20-coding-agent-life-v1.md)
4. [Local evaluation baseline, 2026-10-09](https://github.com/rohitg00/agentmemory/blob/main/docs/benchmarks/2026-10-09-evaluation-baseline.md)
5. [PR #1909: LongMemEval-S json history and chain-of-note reader](https://github.com/rohitg00/agentmemory/pull/1909)
6. [agentmemory evaluation guide, eval/README.md](https://github.com/rohitg00/agentmemory/blob/main/eval/README.md)
