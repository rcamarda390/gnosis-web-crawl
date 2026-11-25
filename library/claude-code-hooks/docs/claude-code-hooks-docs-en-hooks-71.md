---
title: "Hooks reference: FileChanged (cont. 2)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: FileChanged (cont. 2)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-70.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-72.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: FileChanged (cont. 2).

## FileChanged (cont. 2)

| Field | Description |
| :- | :- |
| watchPaths | Array of absolute paths. Replaces the current dynamic watch list. Paths from your matcher configuration are always watched. Use this when your hook script discovers additional files to watch based on the changed file |

FileChanged hooks have no decision control. They can't block the file change from occurring.

Claude Code reads watchPaths and systemMessage from their JSON output and discards continue. In interactive sessions, it shows the systemMessage as a brief terminal notification. The message doesn't reach the SDK message stream.

## WorktreeCreate

Runs when Claude Code creates a worktree in cases such as these:

* You start a session with claude --worktree
* Claude creates a worktree during a session and switches into it with the [EnterWorktree](https://code.claude.com/docs/en/tools-reference) tool
* A [subagent uses isolation: "worktree"](https://code.claude.com/docs/en/sub-agents#choose-the-subagent-scope)
* A [workflow](https://code.claude.com/docs/en/workflows.md#migrate-many-files-in-parallel) runs an agent in its own worktree
* Claude Code isolates a [background session](https://code.claude.com/docs/en/agent-view.md#how-file-edits-are-isolated) in its own worktree
* [claude remote-control](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) in worktree mode starts a session in its own worktree

A WorktreeCreate hook doesn't run for a worktree Claude adds through Bash, and a plugin's hook doesn't run for the one created when you launch with --worktree and [--tmux](https://code.claude.com/docs/en/cli-reference#cli-flags):

* git worktree add through Bash: to inspect or block that command, add a PreToolUse hook with the Bash matcher.
* --worktree with --tmux: Claude Code creates the worktree before it loads plugins, so a WorktreeCreate hook from a plugin doesn't run. To have your hook run with both flags, define it in a settings file instead. Before v2.1.300, a plugin's WorktreeCreate hook didn't run with --worktree alone either.

By default Claude Code creates the isolated working copy with git worktree. Configuring a WorktreeCreate hook replaces that default git behavior, letting you use a different version control system like SVN, Perforce, or Mercurial.

Because the hook replaces the default behavior entirely, [.worktreeinclude](https://code.claude.com/docs/en/worktrees#copy-gitignored-files-into-worktrees) is not processed. If you need to copy local configuration files like .env into the new worktree, do it inside your hook script.
