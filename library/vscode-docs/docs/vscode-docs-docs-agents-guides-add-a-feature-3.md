---
title: "Add a feature to an existing project: 6. Prepare the change for review"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/add-a-feature.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Add a feature to an existing project: 6. Prepare the change for review."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-add-a-feature-2.md
---

# Add a feature to an existing project

> Source: https://code.visualstudio.com/docs/agents/guides/add-a-feature.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Add a feature to an existing project: 6. Prepare the change for review.

## 6. Prepare the change for review

[Review the complete diff](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md), including tests, documentation, and untracked files. Confirm that every change supports the approved feature and that no unrelated work is included.

Ask the agent for a review summary:

```prompt
Summarize this change for a pull request. Explain the user-visible
behavior, how compatibility is preserved, and the validation performed.
List checks that were not run and any remaining limitations. Base the
summary on the actual diff and command output, not only the plan.
Do not commit or publish anything.
```

Review the summary, commit the intended changes, and open a pull request through your team's normal process. Address review feedback with the same scope and acceptance criteria, then rerun the affected checks.

You now have a feature whose implementation, tests, and review summary can be compared with an explicit set of requirements.

## Next steps

* [Adapt agents to your project with instructions and skills](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md).
* [Run independent tasks in separate worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md).
