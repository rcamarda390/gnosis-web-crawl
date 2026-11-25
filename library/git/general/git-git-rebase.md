---
title: "git git-rebase"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-rebase
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-rebase."
relates_to:
  - by-subject/git/general/git-git-rebase-2.md
---

# git git-rebase

> Source: https://git-scm.com/docs/git-rebase · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-rebase.

## NAME

git-rebase - Reapply commits on top of another base tip

## SYNOPSIS

```
git rebase [-i | --interactive] [<options>] [--exec <cmd>]
	[--onto <newbase> | --keep-base] [<upstream> [<branch>]]
git rebase [-i | --interactive] [<options>] [--exec <cmd>] [--onto <newbase>]
	--root [<branch>]
git rebase (--continue|--skip|--abort|--quit|--edit-todo|--show-current-patch)
```

## DESCRIPTION

Transplant a series of commits onto a different starting point. You can also use git rebase to reorder or combine commits: see INTERACTIVE MODE below for how to do that.

For example, imagine that you have been working on the topic branch in this history, and you want to "catch up" to the work done on the master branch.

```
          A---B---C topic
         /
    D---E---F---G master
```

You want to transplant the commits you made on topic since it diverged from master (i.e. A, B, and C), on top of the current master. You can do this by running git rebase master while the topic branch is checked out. If you want to rebase topic while on another branch, git rebase master topic is a shortcut for git checkout topic && git rebase master.

```
                  A'--B'--C' topic
                 /
    D---E---F---G master
```

If there is a merge conflict during this process, git rebase will stop at the first problematic commit and leave conflict markers. If this happens, you can do one of these things:

1.

Resolve the conflict. You can use git diff to find the markers (<<<<<<) and make edits to resolve the conflict. For each file you edit, you need to tell Git that the conflict has been resolved. You can mark the conflict as resolved with git add <filename>. After resolving all of the conflicts, you can continue the rebasing process with

```
git rebase --continue
```

1.

Stop the git rebase and return your branch to its original state with

```
git rebase --abort
```

1.

Skip the commit that caused the merge conflict with

```
git rebase --skip
```

If you don’t specify an <upstream> to rebase onto, the upstream configured in branch.<name>.remote and branch.<name>.merge options will be used (see [git-config[1] ](/docs/git-config) for details) and the --fork-point option is assumed. If you are currently not on any branch or if the current branch does not have a configured upstream, the rebase will abort.

## DESCRIPTION (cont. 1)

Here is a simplified description of what git rebase <upstream> does:

1.

Make a list of all commits on your current branch since it branched off from <upstream> that do not have an equivalent commit in <upstream>.
1.

Check out <upstream> with the equivalent of git checkout --detach <upstream>.
1.

Replay the commits, one by one, in order. This is similar to running git cherry-pick <commit> for each commit. See REBASING MERGES for how merges are handled.
1.

Update your branch to point to the final commit with the equivalent of git checkout -B <branch>.

|    Note  |   When starting the rebase, ORIG_HEAD is set to point to the commit at the tip of the to-be-rebased branch. However, ORIG_HEAD is not guaranteed to still point to that commit at the end of the rebase if other commands that change ORIG_HEAD (like git reset) are used during the rebase. The previous branch tip, however, is accessible using the reflog of the current branch (i.e. @{1}, see [gitrevisions[7] ](/docs/gitrevisions)).  |
