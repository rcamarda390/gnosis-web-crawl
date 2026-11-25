---
title: "git git-merge: CONFIGURATION (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-merge
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-merge: CONFIGURATION (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-merge.md
  - by-subject/git/general/git-git-merge-8.md
  - by-subject/git/general/git-git-merge-10.md
---

# git git-merge

> Source: https://git-scm.com/docs/git-merge · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-merge: CONFIGURATION (cont. 2).

## CONFIGURATION (cont. 2)

Whether Git detects renames. If set to false, rename detection is disabled. If set to true, basic rename detection is enabled. Defaults to the value of diff.renames.  merge.directoryRenames

Whether Git detects directory renames, affecting what happens at merge time to new files added to a directory on one side of history when that directory was renamed on the other side of history. Possible values are:

  false

Directory rename detection is disabled, meaning that such new files will be left behind in the old directory.  true

Directory rename detection is enabled, meaning that such new files will be moved into the new directory.  conflict

A conflict will be reported for such paths.

If merge.renames is false, merge.directoryRenames is ignored and treated as false. Defaults to conflict.   merge.renormalize

Tell Git that canonical representation of files in the repository has changed over time (e.g. earlier commits record text files with CRLF line endings, but recent ones use LF line endings). In such a repository, for each file where a three-way content merge is needed, Git can convert the data recorded in commits to a canonical form before performing a merge to reduce unnecessary conflicts. For more information, see section "Merging branches with differing checkin/checkout attributes" in [gitattributes[5] ](/docs/gitattributes).  merge.stat

What, if anything, to print between ORIG_HEAD and the merge result at the end of the merge. Possible values are:

  false

Show nothing.  true

Show git diff --diffstat --summary ORIG_HEAD.  compact

Show git diff --compact-summary ORIG_HEAD.

but any unrecognised value (e.g., a value added by a future version of Git) is taken as true instead of triggering an error. Defaults to true.   merge.autoStash

## CONFIGURATION (cont. 3)

When set to true, automatically create a temporary stash entry before the operation begins, and apply it after the operation ends. This means that you can run merge on a dirty worktree. However, use with care: the final stash application after a successful merge might result in non-trivial conflicts. This option can be overridden by the --no-autostash and --autostash options of [git-merge[1] ](/docs/git-merge). Defaults to false.  merge.tool

Controls which merge tool is used by [git-mergetool[1] ](/docs/git-mergetool). The list below shows the valid built-in values. Any other value is treated as a custom merge tool and requires that a corresponding mergetool.<tool>.cmd variable is defined.  merge.guitool

Controls which merge tool is used by [git-mergetool[1] ](/docs/git-mergetool) when the -g/--gui flag is specified. The list below shows the valid built-in values. Any other value is treated as a custom merge tool and requires that a corresponding mergetool.<guitool>.cmd variable is defined.

-

araxis
-

bc
-

codecompare
-

deltawalker
-

diffmerge
-

diffuse
-

ecmerge
-

emerge
-

examdiff
-

guiffy
-

gvimdiff
-

kdiff3
-

meld
-

nvimdiff
-

opendiff
-

p4merge
-

smerge
-

tkdiff
-

tortoisemerge
-

vimdiff
-

vscode
-

winmerge
-

xxdiff     merge.verbosity

Controls the amount of output shown by the recursive merge strategy. Level 0 outputs nothing except a final error message if conflicts were detected. Level 1 outputs only conflicts, 2 outputs conflicts and file changes. Level 5 and above outputs debugging information. The default is level 2. Can be overridden by the GIT_MERGE_VERBOSITY environment variable.  merge.<driver>.name

Defines a human-readable name for a custom low-level merge driver. See [gitattributes[5] ](/docs/gitattributes) for details.  merge.<driver>.driver

Defines the command that implements a custom low-level merge driver. See [gitattributes[5] ](/docs/gitattributes) for details.  merge.<driver>.recursive

## CONFIGURATION (cont. 4)

Names a low-level merge driver to be used when performing an internal merge between common ancestors. See [gitattributes[5] ](/docs/gitattributes) for details.
