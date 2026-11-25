---
title: "Sessions & Pull Requests: Worth a look"
category: general
audience: agent
tags: ["codeburn"]
source_url: https://codeburn.app/docs/sessions
last_reviewed: 2026-11-25
verified_against: "codeburn.app/docs snapshot 2026-10-12"
task: "Use Sessions & Pull Requests: Worth a look."
relates_to:
  - by-subject/codeburn/general/codeburn-sessions.md
  - by-subject/codeburn/general/codeburn-sessions-2.md
  - by-subject/codeburn/general/codeburn-sessions-4.md
---

# Sessions & Pull Requests

> Source: https://codeburn.app/docs/sessions · Verified against: codeburn.app/docs snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Sessions & Pull Requests: Worth a look.

## Worth a look

Findings ranked by cost. Findings with only a time cost come after the ones with money. Five show first, and Show N more lists the rest. Each finding has a label, its cost and share ("of session", or "of session + helpers" for helpers), and a Prompt N button that opens the prompt.

| Label | Flagged when |
| --- | --- |
| costly | The costliest prompt is at least 20% of the session, or any prompt is at least 2x the median prompt and at least 10% of the session. |
| helpers | Helpers launched by one prompt, and the helpers they launched, cost at least 10% of the session plus its helpers. |
| tool-heavy | A prompt on one top-tier model (Fable, Opus or Mythos) with at least 5 calls, where at least 75% of the calls ran tools, and the prompt is at least 10% of the session. A prompt already flagged costly is not flagged again. |
| re-reading | Cache reads are at least 50% of the session, over at least 10 calls. |
| failed | A tool step returned an error. It shows the exit code and the line that ended the run, and what the model calls after it cost, up to the next Bash command that succeeded in the same prompt. A step you stopped yourself is marked as stopped by you. |
| carried | Estimate. A tool result or a paste of at least 10K tokens (characters divided by 4) stayed in context: one cache write on the next call, plus a cache read on each later call, up to the next compaction. |
| start context | Estimate. The first call already carried at least 40K tokens: its measured cache write, plus a cache read of its cached part on each later call that read at least that much. |
| idle | Time only. At least 60 seconds inside a prompt with nothing running. |
| slow | Time only. One model call took at least 60 seconds. |

## Worth a look (cont. 1)

Each finding splits its cost into parts: uncached input, output, re-reading context (cache reads), cache writes and web search. Some findings add a lever line, for example: "The context grows through a session; /compact or a fresh session for a new task shrinks what every call re-reads."

Cheaper model: for costly, helpers and tool-heavy findings that ran on one model, the view reprices the same tokens one tier down: Fable to Opus 5.5, any Opus to Sonnet 5, Sonnet to Haiku 4.5. It shows the line only when it is cheaper. It does not predict how many tokens that model would use.

## Spend by prompt and prompts

- Spend by prompt: a bar per prompt, split into this session and the helpers it launched, with flagged prompts marked. Click a bar to open the prompt.
- Prompts: Flagged or All. Each row has the prompt number, time, text, finding labels, cost and wall clock time. Opening a prompt shows its model calls and tool steps on a timeline, and a step's detail: the command and its output, the diff of an edit, or the cost split of a model call.
- Session details: the same figures as the session drawer.

On the command line, the text output prints the headline, verdict, findings, a Spend by prompt table (time, cost, helpers, wall clock and prompt) and the rules.

## How we flag

A fold at the bottom lists the rules above with their thresholds. Figures marked ≈ are estimates. The cost parts are priced separately with CodeBurn's pricing, 1-hour cache writes at their own rate, and add up to the total. Totals use the same parser and pricing as codeburn sessions, over every call in the transcript.

## PR work

In the desktop app, a PR work block lists the pull requests the session opened, with "No pushes after it was opened" or the follow-up rounds and pushes, and the review runs with their cost. The text output does not print it. --format json carries it as prWork.

## Your content stays local

This view shows transcript text: prompts, commands, output and diffs. That text is redacted (API keys, tokens, passwords and private keys are masked), capped in length, and read on demand. It is never cached, never stored, and never synced or sent anywhere.
