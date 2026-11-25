---
title: "Delegate two tasks without mixing their changes: 7. Finish the workflow"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Delegate two tasks without mixing their changes: 7. Finish the workflow."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-5.md
---

# Delegate two tasks without mixing their changes

> Source: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Delegate two tasks without mixing their changes: 7. Finish the workflow.

## 7. Finish the workflow

Before you mark either session done, confirm:

* Each task stayed within its agreed scope, or you explicitly approved a scope change.
* You reviewed and committed each result separately.
* Both results are present on the intended destination branch.
* The combined tests and manual checks pass.
* Any integration fixes are committed.

Continue with your team's normal pull request or review process. Only then [archive the sessions or mark them done](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) in the interface you use. Don't delete a session or its worktree while it contains work that hasn't been preserved.

You now have one tested change assembled from two independently reviewed tasks, with each task's history retained.

## Related resources

* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md)
* [Git branches and worktrees](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-branches-worktrees.md)
