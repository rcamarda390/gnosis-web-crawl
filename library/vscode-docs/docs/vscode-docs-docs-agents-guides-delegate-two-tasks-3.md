---
title: "Delegate two tasks without mixing their changes: 3. Prepare and delegate (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Delegate two tasks without mixing their changes: 3. Prepare and delegate (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-4.md
---

# Delegate two tasks without mixing their changes

> Source: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Delegate two tasks without mixing their changes: 3. Prepare and delegate (cont. 1).

## 3. Prepare and delegate (cont. 1)

1. Select New Worktree and choose the recorded integration branch as the base branch. Don't assume the default selection matches your current branch.

    If your editor layout doesn't offer a base-branch picker, start the session in the Agents window with the required branch. After sending the first prompt, you can [continue that session in the Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).

1. Fill in the following prompt template from task A's brief, then submit it. Replace every angle-bracket placeholder with the task's details and your repository's commands. For dependency setup, use your project's normal procedure for a new checkout.

    ```prompt
    Implement <task-name>.
    Outcome: <expected-outcome>
    Base commit: <starting-commit>

    Before editing, verify that git rev-parse HEAD matches the base commit.
    If it doesn't match, stop and report the difference.

    Limit edits to <allowed-implementation-and-test-files>.
    Acceptance criteria: <acceptance-criteria>
    Preserve this existing behavior: <behavior-to-preserve>
    Out of scope: <files-and-changes-to-avoid>
    Add or update tests for the acceptance criteria.
    If the task requires edits outside this scope, stop and explain the dependency.

    Use <dependency-setup-command> if this worktree needs dependencies, then run <validation-commands>.
    Do not commit, merge, push, deploy, or modify external services.
    Finish with the changed files, validation commands and results, any manual checks still needed, and unresolved concerns.
    ```

1. Create a separate session for task B in the same project. In the Chat view, first use Folder Location to return to the original folder, then select New Chat. In the Agents window, select New Session. Choose the same harness and integration branch as the base, and select New Worktree again. Don't add a chat to the first session.

## 3. Prepare and delegate (cont. 2)

1. Fill in a second copy of the template from task B's brief and submit it to the new session. Use task B's outcome, scope, and validation commands, not task A's. Keep the same base commit.

Use your project's normal setup procedure in each worktree, and provide only configuration that is safe for the agent to access. Don't copy production credentials. For dependency and ignored-file options, see [Prepare a worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md).

Check your setup: Confirm that the two sessions report different worktree paths and branches, but the same starting commit. Run git worktree list in your primary workspace to check the paths and branches. If both tasks are using the same directory, stop them and correct the isolation before they continue.

In the Agents window, hover over each session to compare its Worktree and Branch. These example tasks share a workspace but use separate worktrees:

| README task | Quarterly-total task |
|---|---|
| Screenshot showing the README task's session details with its isolated worktree path and branch. | Screenshot showing the quarterly-total task's session details with a different isolated worktree path and branch. |
