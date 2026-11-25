---
title: "git git-revert"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-revert
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-revert."
relates_to:
  - by-subject/git/general/git-git-revert-2.md
---

# git git-revert

> Source: https://git-scm.com/docs/git-revert · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-revert.

## NAME

git-revert - Revert some existing commits

## SYNOPSIS

```
git revert [--[no-]edit] [-n] [-m <parent-number>] [-s] [-S[<keyid>]] <commit>…​
git revert (--continue | --skip | --abort | --quit)
```

## DESCRIPTION

Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit).

Note: git revert is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). If you want to throw away all uncommitted changes in your working directory, you should see [git-reset[1] ](/docs/git-reset), particularly the --hard option. If you want to extract specific files as they were in another commit, you should see [git-restore[1] ](/docs/git-restore), specifically the --source option. Take care with these alternatives as both will discard uncommitted changes in your working directory.

See "Reset, restore and revert" in [git[1] ](/docs/git) for the differences between the three commands.

## OPTIONS

  <commit>…​

Commits to revert. For a more complete list of ways to spell commit names, see [gitrevisions[7] ](/docs/gitrevisions). Sets of commits can also be given but no traversal is done by default, see [git-rev-list[1] ](/docs/git-rev-list) and its --no-walk option.  -e  --edit

With this option, git revert will let you edit the commit message prior to committing the revert. This is the default if you run the command from a terminal.  -m parent-number  --mainline parent-number

Usually you cannot revert a merge because you do not know which side of the merge should be considered the mainline. This option specifies the parent number (starting from 1) of the mainline and allows revert to reverse the change relative to the specified parent.

Reverting a merge commit declares that you will never want the tree changes brought in by the merge. As a result, later merges will only bring in tree changes introduced by commits that are not ancestors of the previously reverted merge. This may or may not be what you want.

See the [revert-a-faulty-merge How-To](https://git-scm.com/docs/howto/revert-a-faulty-merge) for more details.   --no-edit

With this option, git revert will not start the commit message editor.  --cleanup=<mode>

This option determines how the commit message will be cleaned up before being passed on to the commit machinery. See [git-commit[1] ](/docs/git-commit) for more details. In particular, if the <mode> is given a value of scissors, scissors will be appended to MERGE_MSG before being passed on in the case of a conflict.  -n  --no-commit

Usually the command automatically creates some commits with commit log messages stating which commits were reverted. This flag applies the changes necessary to revert the named commits to your working tree and the index, but does not make the commits. In addition, when this option is used, your index does not have to match the HEAD commit. The revert is done against the beginning state of your index.
