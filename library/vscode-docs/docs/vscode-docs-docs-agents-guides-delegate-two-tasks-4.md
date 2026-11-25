---
title: "Delegate two tasks without mixing their changes: 4. Monitor both tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Delegate two tasks without mixing their changes: 4. Monitor both tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-delegate-two-tasks-5.md
---

# Delegate two tasks without mixing their changes

> Source: https://code.visualstudio.com/docs/agents/guides/delegate-two-tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Delegate two tasks without mixing their changes: 4. Monitor both tasks.

## 4. Monitor both tasks

Use the sessions list to track each task's status. Select a session to inspect its conversation and changes:

* In the Agents window, use the Changes view.
* In the Chat view, opening the task's chat switches the editor to its worktree. Check Folder Location and use Source Control to inspect its changes.

Confirm which session and worktree are active before sending feedback or running commands. In the editor, existing terminals keep their working directories when the folder changes. Open a new terminal or check its directory first. For running tasks and debug sessions, review the [location-switching caveats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md).

To prioritize tasks waiting for input or review, [triage sessions with Inbox mode](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-organize-sessions.md).

> [!TIP]
> In the Agents window, drag sessions to arrange them side by side and compare their progress and changes.

Check each task after its first meaningful change:

* Is it editing only the agreed files?
* Is it following the acceptance criteria?
* Is it waiting for your answer, a required confirmation, or a running command?
* Did setup or testing fail before the agent could validate the change?

If a task starts changing files outside its brief, send a focused correction to that task's session. Replace the placeholders with the specific boundary and the evidence you need:

```prompt
Keep <out-of-scope-files-or-behavior> unchanged. Stop expanding the scope. Explain why <allowed-files> are insufficient for <expected-outcome>, and wait for my decision before editing more files.
```

If either task discovers a shared dependency, pause the affected work. Decide whether to complete that dependency first or assign the shared change to one task and run the dependent work afterward.

## 4. Monitor both tasks (cont. 1)

Separate worktrees can still share ports, databases, and other external resources. Use separate test resources or run those checks one at a time. For an agent that drifts or repeats failures, follow [Get an agent back on track](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-get-agent-back-on-track.md).

## 5. Review each result separately

A completed response is a handoff for review, not proof that the task is correct. Review task A and task B independently before combining them.

1. Select the task's session. In the Agents window, open Changes and select the branch changeset. In the editor, confirm the worktree in Folder Location and review Source Control changes. Inspect all changes, including added tests and new files, rather than only the most recent response.
1. Compare the changes with the task's brief. Check that every acceptance criterion is met, the required existing behavior is preserved, and there are no unrelated edits.
1. Inspect the test output. Verify that the expected tests ran and that a setup failure or skipped test wasn't reported as success.
1. Run the validation commands and complete the manual checks from the brief in that session's worktree. In the Agents window, select Terminal in the session activity bar. In the editor, open a new integrated terminal after switching to the task's worktree. Confirm its working directory before running commands.
1. Send revisions to the same session, then review the revised diff and rerun the affected checks.
1. When the result is ready, review git status --short in the worktree for unintended or untracked files. In the editor, [stage the intended files and commit](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-staging-commits.md). In the Agents window, [commit the session changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) after preserving unrelated work and running the required checks.
1. Record the session branch name and commit. Keep the session available until integration is validated.

Inspect the expected results in the tests, not only whether the tests pass. The assertions should demonstrate the outcome in the task's brief, rather than repeat assumptions from the implementation.

For the full diff and feedback procedures, see [review agent changes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md).
