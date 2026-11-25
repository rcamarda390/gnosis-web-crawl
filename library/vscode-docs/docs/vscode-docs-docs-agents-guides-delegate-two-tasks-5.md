---
title: "Delegate two tasks without mixing their changes: 6. Integrate and retest"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Delegate two tasks without mixing their changes: 6. Integrate and retest."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-6.md
---

# Delegate two tasks without mixing their changes

> Source: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Delegate two tasks without mixing their changes: 6. Integrate and retest.

## 6. Integrate and retest

Merge each reviewed session branch into the integration branch in your primary workspace. Keep the task commits separate so that you can identify each result in the combined history. Choose one integration method:

* From the editor: Return to the original folder with Folder Location and open a new terminal. With the integration branch checked out, run git merge --no-ff <session-branch> using the actual reviewed branch name. This method also works for sessions created in the Agents window.
* From the Agents window: Select the session, open Changes, select the branch changeset, and use Merge Changes.

> [!NOTE]
> Merge Changes is available for worktree sessions with changes and no associated pull request for the session branch. It commits any uncommitted worktree changes before merging. Review all changes first, even if you already committed the task's result. If the session branch has a pull request, use that pull request's review and merge workflow instead.

If either merge fails, follow the recovery steps before continuing.

## 6. Integrate and retest (cont. 1)

1. Confirm that both sessions have stopped editing, that both results are committed, and that your primary working tree is clean.
1. In the primary editor workspace, confirm that the integration branch is checked out. Merge Changes requires the parent repository to be on the session's configured base branch. If you switched branches, switch back before proceeding. In the editor workflow, don't reopen a worktree chat while running integration commands: it changes the editor's folder location.
1. Merge task A's reviewed branch using your chosen method. Wait for the merge to complete before you continue.
1. Return to the primary workspace and run task A's validation commands on the integration branch. If they fail, resolve the failure and commit any fix before you add task B. Confirm that the working tree is clean again.
1. Merge task B's reviewed branch using the same method. Wait for the merge to complete before you continue.
1. In the primary workspace, review the combined diff against the starting commit you recorded. Confirm that both reviewed changes are present and that conflict resolution hasn't removed either task's behavior or tests.
1. Run both targeted test sets and the project's relevant integration checks on the combined branch. Include the existing build, type check, or lint checks required by your project's contribution workflow.
1. Exercise both changed behaviors from the destination workspace, using the manual checks in the task briefs:

    * Confirm task A's expected outcome with task B's changes present.
    * Confirm task B's expected outcome with task A's changes present.
    * Check the existing behavior that both briefs require you to preserve.

Passing tests in each worktree doesn't prove the combined change works. If integration introduces a failure, investigate it on the destination branch where both changes are present. Commit any follow-up fix and rerun the affected checks.

## If a merge fails

Read the error before you retry. If the primary workspace has uncommitted changes or the wrong branch checked out, correct that state first.

If Git reports conflicts, open the primary workspace, inspect both versions, and preserve both tasks' requirements. Don't accept one side wholesale to make the conflict disappear. [Resolve the conflicts](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-merge-conflicts.md) and complete that merge before you run tests or start the next merge. A failed merge can leave the session's work committed even though integration didn't complete.

Integrate one task at a time and follow the same validation steps after resolving a failure. Don't also apply a successfully merged task through another integration action.
