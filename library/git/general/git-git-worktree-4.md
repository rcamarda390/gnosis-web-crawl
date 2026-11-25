---
title: "git git-worktree: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-worktree
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-worktree: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-worktree.md
  - by-subject/git/general/git-git-worktree-3.md
  - by-subject/git/general/git-git-worktree-5.md
---

# git git-worktree

> Source: https://git-scm.com/docs/git-worktree · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-worktree: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

This can also be set up as the default behaviour by using the worktree.guessRemote config option.   --relative-paths  --no-relative-paths

Link worktrees using relative paths or absolute paths (default). Overrides the worktree.useRelativePaths config option, see [git-config[1] ](/docs/git-config).

With repair, the linking files will be updated if there’s an absolute/relative mismatch, even if the links are correct.   --track  --no-track

When creating a new branch, if <commit-ish> is a branch, mark it as "upstream" from the new branch. This is the default if <commit-ish> is a remote-tracking branch. See --track in [git-branch[1] ](/docs/git-branch) for details.  --lock

Keep the worktree locked after creation. This is the equivalent of git worktree lock after git worktree add, but without a race condition.  -n  --dry-run

With prune, do not remove anything; just report what it would remove.  --orphan

With add, make the new worktree and index empty, associating the worktree with a new unborn branch named <new-branch>.  --porcelain

With list, output in an easy-to-parse format for scripts. This format will remain stable across Git versions and regardless of user configuration. It is recommended to combine this with -z. See below for details.  -z

Terminate each line with a NUL rather than a newline when --porcelain is specified with list. This makes it possible to parse the output when a worktree path contains a newline character.  -q  --quiet

With add, suppress feedback messages.  -v  --verbose

With prune, report all removals.

With list, output additional information about worktrees (see below).   --expire <time>

With prune, only prune missing worktrees if older than <time>.

With list, annotate missing worktrees as prunable if they are older than <time>.   --reason <string>

With lock or with add --lock, an explanation why the worktree is locked.  <worktree>

Worktrees can be identified by path, either relative or absolute.

## OPTIONS (cont. 2)

If the last path components in the worktree’s path is unique among worktrees, it can be used to identify a worktree. For example if you only have two worktrees, at /abc/def/ghi and /abc/def/ggg, then ghi or def/ghi is enough to point to the former worktree.

## REFS

When using multiple worktrees, some refs are shared between all worktrees, but others are specific to an individual worktree. One example is HEAD, which is different for each worktree. This section is about the sharing rules and how to access refs of one worktree from another.

In general, all pseudo refs are per-worktree and all refs starting with refs/ are shared. Pseudo refs are ones like HEAD which are directly under $GIT_DIR instead of inside $GIT_DIR/refs. There are exceptions, however: refs inside refs/bisect, refs/worktree and refs/rewritten are not shared.

Refs that are per-worktree can still be accessed from another worktree via two special paths, main-worktree and worktrees. The former gives access to per-worktree refs of the main worktree, while the latter to all linked worktrees.

For example, main-worktree/HEAD or main-worktree/refs/bisect/good resolve to the same value as the main worktree’s HEAD and refs/bisect/good respectively. Similarly, worktrees/foo/HEAD or worktrees/bar/refs/bisect/bad are the same as $GIT_COMMON_DIR/worktrees/foo/HEAD and $GIT_COMMON_DIR/worktrees/bar/refs/bisect/bad.

To access refs, it’s best not to look inside $GIT_DIR directly. Instead use commands such as [git-rev-parse[1] ](/docs/git-rev-parse) or [git-update-ref[1] ](/docs/git-update-ref) which will handle refs correctly.
