---
title: "codeburn-repo README: Questions (cont. 1)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Questions (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-8.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-10.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Questions (cont. 1).

## Questions (cont. 1)

Open that session in the Sessions drawer for the per-turn cost, then run codeburn context and pick it from the list. codeburn context prints what filled the context window: assistant split into text, reasoning and tool calls with a row per tool, user split into text, images and compaction summaries, and tool with the tool-result total, which is usually the biggest line. It also counts how many compactions happened, which is the usual sign of an hour spent re-reading. The block sizes are estimated from character counts. The exact context figure comes from the last call's reported usage, and the output labels it as such.

</details>

<details>
<summary><strong>Is Opus worth it, or would Sonnet have done the same job?</strong></summary>

Run codeburn compare, or press c in the dashboard, to put two models side by side on your own history: one-shot rate, retry rate, self-correction, cost per call, cost per edit, cache hit rate. Cohorts mode narrows that to the same kind of work, one row per edit turn, with median and P90 cost per edit turn and the sample list you can read yourself. Turns that mixed two models are excluded and counted, never assigned to one. codeburn optimize goes further and prints a Model defaults recommendation when a project has enough edit turns to judge: a cheaper model you already used there whose one-shot rate held up, applied with codeburn act apply-model <project>. See [Cohort comparison](by-subject/codeburn-repo/docs/codeburn-repo-docs-compare-cohorts.md).

</details>

<details>
<summary><strong>Which project costs the most, and which branch inside it?</strong></summary>

## Questions (cont. 2)

Open the Spend page and pick a project in the By branch panel. Each branch row shows its cost, calls, tokens, distinct sessions and activity window, attributed turn by turn, so a session that switched branches lands on both rows with its own slice instead of counting twice. From the terminal the same report is codeburn spend --format branch-json. Branch is recorded per turn by Claude Code and by almost nothing else, so the coverage note under the rows splits the project three ways: spend on named branches, spend before a branch was recorded, and spend from tools that carry no branch at all. See [Spend by branch](by-subject/codeburn-repo/docs/codeburn-repo-docs-by-branch.md).

</details>

<details>
<summary><strong>Do my subagents cost more than they save?</strong></summary>

codeburn sessions --by-work-unit gives one row per orchestration root with its delegated children folded underneath, so the parent and its fan-out read as one number. codeburn models --by-agent splits each model's spend by the Claude subagent that drove it, with main sessions and other tools bucketed under main. The dashboard has a Claude Agent Types panel with calls and cost per agent type, and Delegation is one of the task categories. CodeBurn tells you what the fan-out cost. Whether the same work would have been cheaper in one long session is not something it can measure.

</details>

<details>
<summary><strong>What did that pull request cost me?</strong></summary>
