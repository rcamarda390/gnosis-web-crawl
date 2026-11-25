---
title: "Hooks reference: WorktreeRemove"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: WorktreeRemove."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-72.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-74.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: WorktreeRemove.

## WorktreeRemove

Runs when Claude Code cleans up a worktree that your WorktreeCreate hook created. The event fires when:

* You exit an interactive [worktree session](https://code.claude.com/docs/en/worktrees.md#start-claude-in-a-worktree) and choose to remove the worktree when Claude Code prompts you
* You exit an interactive worktree session you haven't [named](https://code.claude.com/docs/en/sessions.md#name-your-sessions), Claude Code finds no changed or untracked files, and it removes the worktree without prompting you
* You delete a [background session](https://code.claude.com/docs/en/agent-view.md#what-deleting-a-session-removes) that runs in the worktree
* You ask Claude to exit and remove the worktree during a session, and Claude removes it with the [ExitWorktree](https://code.claude.com/docs/en/tools-reference) tool
* A session that [claude remote-control](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) started in worktree mode ends without crashing, and Claude Code finds no changed or untracked files and no new commits in its worktree
* You stop claude remote-control while sessions it started in worktree mode are still running, and Claude Code finds no changed or untracked files and no new commits in their worktrees

When a subagent or a workflow agent finishes, Claude Code keeps the worktree your WorktreeCreate hook made for it and doesn't run your WorktreeRemove hook. Remove those worktrees yourself when the work is done.

When claude remote-control cleans up a worktree, expect your hook to run without a prompt. If you ask Claude to remove a hook-created worktree, expect ExitWorktree to refuse unless Claude passes [discard_changes: true](https://code.claude.com/docs/en/agent-sdk/typescript#exitworktree).

## WorktreeRemove (cont. 1)

Claude Code uses git to look for changed or untracked files, so it finds none in a worktree that isn't a git checkout or inside one, even when the directory holds uncommitted work. Check for that work in your WorktreeRemove hook before it deletes anything.

For git-based worktrees, Claude Code handles cleanup automatically with git worktree remove. If you configured a WorktreeCreate hook, pair it with a WorktreeRemove hook to control cleanup:

* No WorktreeRemove hook: Claude Code falls back to git for a removal at exit or through ExitWorktree, and keeps the worktree when claude remote-control cleans up:
  * You exit a worktree session, or Claude calls ExitWorktree: Claude Code removes the path your WorktreeCreate hook returned as git worktree remove --force would, so a worktree git recognizes is removed. A worktree git doesn't recognize, for example one your hook created with a non-git version control system, stays on disk.
  * claude remote-control cleans up a session's worktree: the worktree stays on disk, and the terminal running claude remote-control shows worktree removal failed, kept: <path>.
  * You delete a background session: see [What deleting a session removes](https://code.claude.com/docs/en/agent-view.md#what-deleting-a-session-removes).
* Hook exits 0: if the worktree's directory is still there, remove it yourself, because Claude Code doesn't fall back to git.
* Hook exits non-zero: the removal fails if the directory at worktree_path still exists afterward, and the worktree stays on disk with no git fallback. A hook that deleted the directory before exiting non-zero counts as removed. For how the failure is reported, see WorktreeRemove input.
