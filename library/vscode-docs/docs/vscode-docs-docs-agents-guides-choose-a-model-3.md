---
title: "Compare and choose models for your coding tasks: Review the results and choose"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/choose-a-model.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Compare and choose models for your coding tasks: Review the results and choose."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model-2.md
---

# Compare and choose models for your coding tasks

> Source: https://code.visualstudio.com/docs/agents/guides/choose-a-model.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Compare and choose models for your coding tasks: Review the results and choose.

## Review the results and choose

If you selected a judge, it evaluates the attempts and provides a scorecard with a recommendation, validation evidence, time, and token usage. Select Open Attempt N to inspect a session and its changes.

Screenshot showing the judge scorecard with a recommended attempt, time and token usage, and validation evidence.

With or without a judge, make the final decision using these checks:

| Check | How to decide |
|---|---|
| Correctness | Review the changes and run the relevant tests in the attempt's worktree. Reject results that miss the task's requirements, even if they are faster or cheaper. |
| Maintainability | Prefer focused changes that follow your project's conventions and don't require unrelated dependencies or edits. |
| Time and effort | Include your review, follow-up prompts, and manual corrections, not only the initial response time. |
| Cost | Check reported AI credit usage, including follow-ups. Account for judge usage separately as comparison overhead. |

The judge's recommendation isn't proof of correctness.

#### Check credit usage

Open an attempt's chat session to inspect its reported usage:

* Per request: hover over a chat response to see that turn's credit consumption.

* Per session: select the context window control in the chat input. The Session Info popover shows the total reported credits under Session Cost.

Compare each attempt's session total after any follow-up corrections. Account for the judge's session usage separately as comparison overhead, rather than adding it to one candidate's cost.

Token totals, including those in the judge's scorecard, can be incomplete and aren't AI credit costs. If credit usage isn't shown, treat it as unknown, not zero. For monthly usage details, see [Monitor your usage](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

## Review the results and choose (cont. 1)

Open the attempt that meets your requirements and continue there. Before keeping its implementation, [review and integrate the worktree changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md). Selecting a result doesn't merge it into your original working tree.

## Compare Fusion, Auto, or models in separate sessions

Compare Models doesn't offer Fusion or Auto and isn't available in the Chat view. Use separate sessions for those comparisons. This is also an alternative when you need manual approvals that your worktree session doesn't offer.

<details>
<summary>Compare using separate sessions</summary>

1. Create separate worktrees from the same starting commit. Don't start a candidate from another attempt's changes.
1. Open each worktree as its own workspace and start a fresh chat. For manual approvals, use folder sessions with a supported permission level.
1. Keep the same harness, instructions, tools, permissions, and project setup. Select Fusion, Auto, or an individual model, and note its configuration.
1. Send the same prompt without including other attempts' answers. Apply the same review checks to every result.

Compare Fusion's complete result and usage, not an assumed underlying model. If you change harnesses too, you're comparing complete agent setups rather than only models.

</details>

## Decide what to use next

* The result works for you: keep the model or automatic selection approach for similar tasks. No further comparison is required.

* The result misses your requirements: check the prompt, context, and project setup before changing models. Use [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md) to choose a recovery action.

* You're choosing for recurring work: try the promising option on another representative task before treating it as your default. One successful attempt doesn't establish the best model for every task.

Revisit your choice when your work, available models, or pricing changes.

## Related resources

* [Understand language models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md)
* [Find prompt examples](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-prompt-examples.md)
