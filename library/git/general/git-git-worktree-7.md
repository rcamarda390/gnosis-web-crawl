---
title: "git git-worktree: CONFIGURATION"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-worktree
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-worktree: CONFIGURATION."
relates_to:
  - by-subject/git/general/git-git-worktree.md
  - by-subject/git/general/git-git-worktree-6.md
---

# git git-worktree

> Source: https://git-scm.com/docs/git-worktree · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-worktree: CONFIGURATION.

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  worktree.guessRemote

If no branch is specified and neither -b nor -B nor --detach is used, then git worktree add defaults to creating a new branch from HEAD. If worktree.guessRemote is set to true, worktree add tries to find a remote-tracking branch whose name uniquely matches the new branch name. If such a branch exists, it is checked out and set as "upstream" for the new branch. If multiple matches are found, the command fails. If no such match can be found, it falls back to creating a new branch from the current HEAD.  worktree.useRelativePaths

Link worktrees using relative paths (when "true") or absolute paths (when "false"). This is particularly useful for setups where the repository and worktrees may be moved between different locations or environments. Defaults to "false".

Note that setting worktree.useRelativePaths to "true" implies enabling the extensions.relativeWorktrees config (see [git-config[1] ](/docs/git-config)), thus making it incompatible with older versions of Git.

## BUGS

Multiple checkout in general is still experimental, and the support for submodules is incomplete. It is NOT recommended to make multiple checkouts of a superproject.

## GIT

Part of the [git[1] ](/docs/git) suite

### worktree
