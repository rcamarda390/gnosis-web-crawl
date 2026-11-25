---
title: "git git-checkout: ARGUMENT DISAMBIGUATION"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-checkout
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-checkout: ARGUMENT DISAMBIGUATION."
relates_to:
  - by-subject/git/general/git-git-checkout.md
  - by-subject/git/general/git-git-checkout-5.md
  - by-subject/git/general/git-git-checkout-7.md
---

# git git-checkout

> Source: https://git-scm.com/docs/git-checkout · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-checkout: ARGUMENT DISAMBIGUATION.

## ARGUMENT DISAMBIGUATION

When you run git checkout <something>, Git tries to guess whether <something> is intended to be a branch, a commit, or a set of file(s), and then either switches to that branch or commit, or restores the specified files.

If there’s any ambiguity, Git will treat <something> as a branch or commit, but you can use the double dash -- to force Git to treat the parameter as a list of files and/or directories, like this:

```
git checkout -- file.txt
```

## 1. Paths

The following sequence checks out the master branch, reverts the Makefile to two revisions back, deletes hello.c by mistake, and gets it back from the index.

```
$ git checkout master             (1)
$ git checkout master~2 Makefile  (2)
$ rm -f hello.c
$ git checkout hello.c            (3)
```

1.

switch branch
1.

take a file out of another commit
1.

restore hello.c from the index

If you want to check out all C source files out of the index, you can say

```
$ git checkout -- '*.c'
```

Note the quotes around *.c. The file hello.c will also be checked out, even though it is no longer in the working tree, because the file globbing is used to match entries in the index (not in the working tree by the shell).

If you have an unfortunate branch that is named hello.c, this step would be confused as an instruction to switch to that branch. You should instead write:

```
$ git checkout -- hello.c
```

## 2. Merge

After working in the wrong branch, switching to the correct branch would be done using:

```
$ git checkout mytopic
```

However, your "wrong" branch and correct mytopic branch may differ in files that you have modified locally, in which case the above checkout would fail like this:

```
$ git checkout mytopic
error: You have local changes to 'frotz'; not switching branches.
```

You can give the -m flag to the command, which will carry your local changes to the new branch:

```
$ git checkout -m mytopic
Applied autostash.
Switched to branch 'mytopic'
The following paths have local changes:
M	frotz
```

After the switch, the local modifications are reapplied and are not registered in your index file, so git diff would show you what changes you made since the tip of the new branch.

## 3. Merge conflict

When the --merge (-m) option is given and the local changes overlap with the changes in the branch we’re switching to, the changes are stashed and reapplied after the switch. If this process results in conflicts, the stash entry is saved and a message is printed:

```
$ git checkout -m mytopic
Your local changes are stashed, however applying them
resulted in conflicts.  You can either resolve the conflicts
and then discard the stash with "git stash drop", or, if you
do not want to resolve them now, run "git reset --hard" and
apply the local changes later by running "git stash pop".
```
