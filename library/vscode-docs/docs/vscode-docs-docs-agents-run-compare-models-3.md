---
title: "Compare model results: Synthesize a combined result"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/compare-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Compare model results: Synthesize a combined result."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models-2.md
---

# Compare model results

> Source: https://code.visualstudio.com/docs/agents/run/compare-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Compare model results: Synthesize a combined result.

## Synthesize a combined result

If you configured both a judge and a synthesizer, select Synthesize after reviewing the verdict. Add optional instructions to focus the synthesis on specific strengths, constraints, or corrections.

The synthesizer uses the judge verdict and strengths from the attempts to create a new grouped session. For repository comparisons, it produces a new implementation in another isolated worktree. For folderless comparisons, it combines the responses into a new answer. It doesn't modify the original attempts or your working tree.

Synthesis doesn't automatically merge code changes. Review and validate the combined result separately.

## Continue with a result

Open the attempt or synthesized session that you want to continue. For a folderless comparison, continue the conversation in the chat you choose. For code changes, review all changed and untracked files, run the relevant tests, and make any needed revisions.

When a repository result is ready, follow the [agent change review and worktree integration workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). Comparison doesn't automatically merge, push, or create a pull request for the selected result.

Each attempt, judge evaluation, and synthesis is separate model work. Consider the additional model usage when you choose the number of attempts and whether to enable evaluation or synthesis.

## Related resources

* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
* [Use Git branches and worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md)
