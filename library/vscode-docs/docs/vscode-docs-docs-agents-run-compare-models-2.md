---
title: "Compare model results: Run the same task across attempts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/compare-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Compare model results: Run the same task across attempts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models-3.md
---

# Compare model results

> Source: https://code.visualstudio.com/docs/agents/run/compare-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Compare model results: Run the same task across attempts.

## Run the same task across attempts

Enter one bounded prompt that gives every attempt the same goal and success criteria. For a repository comparison, use a coding task such as:

```prompt
Add validation to the profile form so the display name is required and no longer
than 50 characters. Show an inline error, preserve the existing form styles, and
add focused tests for valid, empty, and overlong names. Don't change other forms.
```

For a folderless comparison, ask a question or request a plan, such as outlining the trade-offs between two API designs.

Screenshot showing a comparison prompt and the Run 4 Attempts button.

Select Run N Attempts, where N is the number of attempts you configured. All attempts start concurrently as independent sessions. The results appear in a tiled grid by default, where you can monitor each attempt and open its session.

Screenshot showing two model comparison attempts running side by side in a grid.

For repository comparisons, each attempt works in its own Git worktree based on the repository's committed state. It doesn't include changes that are uncommitted in your original working tree. Git-ignored files and dependencies might also be absent. For requirements and dependency setup, see [Prepare a worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

> [!CAUTION]
> Repository comparisons started from Compare Models use worktree sessions with Allow all, which skips tool approval prompts. Worktrees separate edits, not the agent's access to your machine or network. Review [approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) and [agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) before you run a comparison.

## Ask an agent to run a comparison

feature(agent-driven-model-comparisons)

Ask an agent in an existing conversation to compare available models on a task and summarize the results. Enable setting(sessions.chat.compareAgents.tools.enabled) (off by default) and setting(sessions.chat.compareAgents.enabled) first. Comparisons inherit the conversation's workspace and permissions. Synthesis remains a separate, user-initiated action.

For example:

```prompt
Compare two available models on the task 'Suggest tests for a command-line calculator'.
Use a judge to evaluate their answers.
```

The comparison appears beneath the conversation that started it in the sessions list. Select Open Comparison in the agent's tool response to open the results.

## Compare the results

After the attempts finish, compare them manually or use the judge scorecard:

* Review the responses and, for repository comparisons, changed files for each attempt.
* Check whether each result meets the prompt's constraints. For code changes, also check that the implementation follows the repository's conventions.
* For code changes, run the relevant tests and checks in promising attempts.

If you configured a judge, evaluation starts automatically after the attempts finish. The scorecard includes a recommendation, time and token usage for each attempt, and expandable rationale with validation evidence. Select Open Attempt N to inspect an attempt's full session.

Token values can be lower bounds rather than complete totals. The scorecard doesn't measure credit or currency costs.

Screenshot showing the judge scorecard with the recommended attempt, time and token usage, validation evidence, and Synthesize action.

> [!IMPORTANT]
> A judge's assessment isn't proof that a result is correct. Verify the evidence. For code changes, review the code and run the project's tests before you integrate a result.
