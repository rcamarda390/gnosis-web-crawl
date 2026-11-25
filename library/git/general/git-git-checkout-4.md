---
title: "git git-checkout: OPTIONS (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-checkout
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-checkout: OPTIONS (cont. 4)."
relates_to:
  - by-subject/git/general/git-git-checkout.md
  - by-subject/git/general/git-git-checkout-3.md
  - by-subject/git/general/git-git-checkout-5.md
---

# git git-checkout

> Source: https://git-scm.com/docs/git-checkout · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-checkout: OPTIONS (cont. 4).

## OPTIONS (cont. 4)

Generate diffs with <n> lines of context. The number of context lines defaults to diff.context or 3 if the configuration variable is unset. (-U without <n> is silently accepted as a synonym for -p due to a historical accident).  --inter-hunk-context=<n>

Show the context between diff hunks, up to the specified <number> of lines, thereby fusing hunks that are close to each other. Defaults to diff.interHunkContext or 0 if the config option is unset.  --ignore-other-worktrees

git checkout refuses when the wanted branch is already checked out or otherwise in use by another worktree. This option makes it check the branch out anyway. In other words, the branch can be in use by more than one worktree.  --overwrite-ignore  --no-overwrite-ignore

Silently overwrite ignored files when switching branches. This is the default behavior. Use --no-overwrite-ignore to abort the operation when the new branch contains ignored files.  --recurse-submodules  --no-recurse-submodules

Using --recurse-submodules will update the content of all active submodules according to the commit recorded in the superproject. If local modifications in a submodule would be overwritten the checkout will fail unless -f is used. If nothing (or --no-recurse-submodules) is used, submodules working trees will not be updated. Just like [git-submodule[1] ](/docs/git-submodule), this will detach HEAD of the submodule.  --overlay  --no-overlay

In the default overlay mode, git checkout never removes files from the index or the working tree. When specifying --no-overlay, files that appear in the index and working tree, but not in <tree-ish> are removed, to make them match <tree-ish> exactly.  --pathspec-from-file=<file>

## OPTIONS (cont. 5)

Pathspec is passed in <file> instead of commandline args. If <file> is exactly - then standard input is used. Pathspec elements are separated by LF or CR/LF. Pathspec elements can be quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)). See also --pathspec-file-nul and global --literal-pathspecs.  --pathspec-file-nul

Only meaningful with --pathspec-from-file. Pathspec elements are separated with NUL character and all other characters are taken literally (including newlines and quotes).  <branch>

Branch to checkout; if it refers to a branch (i.e., a name that, when prepended with "refs/heads/", is a valid ref), then that branch is checked out. Otherwise, if it refers to a valid commit, your HEAD becomes "detached" and you are no longer on any branch (see below for details).

You can use the @{-N} syntax to refer to the N-th last branch/commit checked out using "git checkout" operation. You may also specify - which is synonymous to @{-1}.

As a special case, you may use <rev-a>...<rev-b> as a shortcut for the merge base of <rev-a> and <rev-b> if there is exactly one merge base. You can leave out at most one of <rev-a> and <rev-b>, in which case it defaults to HEAD.   <new-branch>

Name for the new branch.  <start-point>

The name of a commit at which to start the new branch; see [git-branch[1] ](/docs/git-branch) for details. Defaults to HEAD.

As a special case, you may use <rev-a>...<rev-b> as a shortcut for the merge base of <rev-a> and <rev-b> if there is exactly one merge base. You can leave out at most one of <rev-a> and <rev-b>, in which case it defaults to HEAD.   <tree-ish>

Tree to checkout from (when paths are given). If not specified, the index will be used.

As a special case, you may use <rev-a>...<rev-b> as a shortcut for the merge base of <rev-a> and <rev-b> if there is exactly one merge base. You can leave out at most one of <rev-a> and <rev-b>, in which case it defaults to HEAD.   --

## OPTIONS (cont. 6)

Do not interpret any more arguments as options.  <pathspec>...

Limits the paths affected by the operation.

For more details, see the pathspec entry in [gitglossary[7] ](/docs/gitglossary).
