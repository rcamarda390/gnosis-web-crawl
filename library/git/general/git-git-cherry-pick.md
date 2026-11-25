---
title: "git git-cherry-pick"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-cherry-pick
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-cherry-pick."
relates_to:
  - by-subject/git/general/git-git-cherry-pick-2.md
---

# git git-cherry-pick

> Source: https://git-scm.com/docs/git-cherry-pick · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-cherry-pick.

## NAME

git-cherry-pick - Apply the changes introduced by some existing commits

## SYNOPSIS

```
git cherry-pick [--edit] [-n] [-m <parent-number>] [-s] [-x] [--ff]
		  [-S[<keyid>]] <commit>…​
git cherry-pick (--continue | --skip | --abort | --quit)
```

## DESCRIPTION

Given one or more existing commits, apply the change each one introduces, recording a new commit for each. This requires your working tree to be clean (no modifications from the HEAD commit).

When it is not obvious how to apply a change, the following happens:

1.

The current branch and HEAD pointer stay at the last commit successfully made.
1.

The CHERRY_PICK_HEAD ref is set to point at the commit that introduced the change that is difficult to apply, unless the --no-commit option was given.
1.

Paths in which the change applied cleanly are updated both in the index file and in your working tree.
1.

For conflicting paths, the index file records up to three versions, as described in the "TRUE MERGE" section of [git-merge[1] ](/docs/git-merge). The working tree files will include a description of the conflict bracketed by the usual conflict markers <<<<<<< and >>>>>>>.
1.

No other modifications are made.

See [git-merge[1] ](/docs/git-merge) for some hints on resolving such conflicts.

## OPTIONS

  <commit>…​

Commits to cherry-pick. For a more complete list of ways to spell commits, see [gitrevisions[7] ](/docs/gitrevisions). Sets of commits can be passed but no traversal is done by default, as if the --no-walk option was specified, see [git-rev-list[1] ](/docs/git-rev-list). Note that specifying a range will feed all <commit>…​ arguments to a single revision walk (see a later example that uses maint master..next).  -e  --edit

With this option, git cherry-pick will let you edit the commit message prior to committing.  --cleanup=<mode>

This option determines how the commit message will be cleaned up before being passed on to the commit machinery. See [git-commit[1] ](/docs/git-commit) for more details. In particular, if the <mode> is given a value of scissors, scissors will be appended to MERGE_MSG before being passed on in the case of a conflict.  -x

When recording the commit, append a line that says "(cherry picked from commit …​)" to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. Do not use this option if you are cherry-picking from your private branch because the information is useless to the recipient. If on the other hand you are cherry-picking between two publicly visible branches (e.g. backporting a fix to a maintenance branch for an older release from a development branch), adding this information can be useful.  -r

It used to be that the command defaulted to do -x described above, and -r was to disable it. Now the default is not to do -x so this option is a no-op.  -m <parent-number>  --mainline <parent-number>

Usually you cannot cherry-pick a merge because you do not know which side of the merge should be considered the mainline. This option specifies the parent number (starting from 1) of the mainline and allows cherry-pick to replay the change relative to the specified parent.  -n  --no-commit
