---
title: "Use the Agents window: Integrate the result"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Integrate the result."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-7.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Integrate the result.

## Integrate the result

Committing records the changes but doesn't necessarily put them in the branch where you need them:

* With Branch isolation, edits are already in the selected folder. Follow your normal branch and pull request workflow.
* With New Worktree, edits remain in the separate worktree. Integrate the reviewed branch into your target branch locally, or create a pull request. For a parallel-work example, follow [Integrate and retest](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md).

After combining changes from multiple sessions, rerun the relevant checks on the combined result. Keep the sessions available until that validation is complete, then [mark finished sessions as done](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

To reclaim disk space from inactive or leftover worktrees, run Chat: Open Worktree Cleanup. The [shared cleanup procedure](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md) covers both windows, local and remote worktrees, and what is preserved.

## Create a pull request

If the session doesn't already have a pull request:

1. Select Create PR in the title bar. Review the repository, source and base branches, and generated title and description. You can edit the text while generation finishes.

1. Select Create as Draft if the changes aren't ready for review.

1. Under After creation, choose Merge Manually to retain control of merging, or Auto-Merge to let GitHub merge when required checks and approvals pass. For auto-merge, select the merge method. Auto-merge isn't available for drafts and doesn't fix failed checks or review feedback.

    The optional Agent merge choice (Experimental) can ask the agent to address blockers. Review its configuration and safeguards before selecting it.

1. Select Create PR. Any uncommitted changes are committed and the branch is pushed before the pull request is created.

To have the agent create the pull request instead, select Pull Request Actions > Send Create PR Message in the form. This asks the agent to generate its own title and description, rather than use the form's text, with your selected draft status and merge options.

## Remove a pull request from a session

To remove a pull request artifact without closing the pull request on GitHub, right-click its pill above the chat input and select Remove Pull Request Artifact from Session. If the pill contains multiple pull requests, open its dropdown and select the action for the relevant pull request.

A separate association, such as the one created when you start a session from a pull request, remains unchanged.

## Other ways to start a session

Use these workflows when your task needs a different starting point or execution environment.
