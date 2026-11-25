---
title: "Compare model results"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/compare-models.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Compare model results."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-compare-models-2.md
---

# Compare model results

> Source: https://code.visualstudio.com/docs/agents/run/compare-models.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Compare model results.

Run the same prompt with multiple models or agent harnesses in the Agents window, then compare their responses or implementations side by side. Use a folderless chat to compare ideas and plans, or a Git repository to compare code changes in isolated worktrees. Choose the strongest attempt or synthesize a combined result from the best parts of several attempts.

Model comparison is available only in the Agents window. It isn't available in the editor Chat view.

For help deciding when to compare models, evaluating results, and trying Fusion separately, follow the [Compare and choose models guide](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-choose-a-model.md).

## Prerequisites

Before you start, make sure you have:

* Met the [Agents window prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).
* Access to an eligible Agent Host harness.

For a folderless comparison, use a harness that supports [quick chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md). Folderless comparisons run independent chats without worktrees.

The models and harnesses available for comparison depend on your setup, credentials, and enterprise policies. Learn how to [configure and choose an agent harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

## Configure a comparison

Model comparison is on by default. If Compare Models isn't shown for an eligible new session, check that setting(sessions.chat.compareAgents.enabled) is enabled in Settings.

1. In the Agents window, select New, and then select the Git repository for the task. To compare responses without a repository, [start a quick chat](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) instead.

1. Open the model picker and select Compare Models (scale icon).

Screenshot showing the model picker with the Compare Models option selected.

1. Add between two and 10 models.

    Choose from the models available to your agent harnesses. When available, you can mix Copilot, Anthropic Claude, and OpenAI Codex attempts. [Copilot Fusion](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) and its supported effort tiers are also available. Auto isn't available for comparisons.

    For models that support thinking effort, add the same model more than once and select a different effort for each attempt.

1. Optionally select Configure Judge, and then choose a judge model to evaluate the attempts automatically.

1. To combine results later, select Configure Synthesis and choose a synthesizer model.

    Configure the judge and synthesizer before you run the comparison. Without a judge, compare the attempts manually. Synthesis requires both a judge and a synthesizer.

1. Select Done. To compare attempts without a judge or synthesizer, select Done directly after choosing the attempts.
