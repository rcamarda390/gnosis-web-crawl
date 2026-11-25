---
title: "git git-bisect: Avoiding testing a commit"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-bisect
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-bisect: Avoiding testing a commit."
relates_to:
  - by-subject/git/general/git-git-bisect.md
  - by-subject/git/general/git-git-bisect-2.md
  - by-subject/git/general/git-git-bisect-4.md
---

# git git-bisect

> Source: https://git-scm.com/docs/git-bisect · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-bisect: Avoiding testing a commit.

## Avoiding testing a commit

If, in the middle of a bisect session, you know that the suggested revision is not a good one to test (e.g. it fails to build and you know that the failure does not have anything to do with the bug you are chasing), you can manually select a nearby commit and test that one instead.

For example:

```
$ git bisect good/bad			# previous round was good or bad.
Bisecting: 337 revisions left to test after this (roughly 9 steps)
$ git bisect visualize			# oops, that is uninteresting.
$ git reset --hard HEAD~3		# try 3 revisions before what
					# was suggested
```

Then compile and test the chosen revision, and afterwards mark the revision as good or bad in the usual manner.

## Bisect skip

Instead of choosing a nearby commit by yourself, you can ask Git to do it for you by issuing the command:

```
$ git bisect skip                 # Current version cannot be tested
```

However, if you skip a commit adjacent to the one you are looking for, Git will be unable to tell exactly which of those commits was the first bad one.

You can also skip a range of commits, instead of just one commit, using range notation. For example:

```
$ git bisect skip v2.5..v2.6
```

This tells the bisect process that no commit after v2.5, up to and including v2.6, should be tested.

Note that if you also want to skip the first commit of the range you would issue the command:

```
$ git bisect skip v2.5 v2.5..v2.6
```

This tells the bisect process that the commits between v2.5 and v2.6 (inclusive) should be skipped.

## Bisect next

Normally, after marking a revision as good or bad, Git automatically computes and checks out the next revision to test. However, if you need to explicitly request the next bisection step, you can use:

```
$ git bisect next
```

You might use this to resume the bisection process after interrupting it by checking out a different revision.

## Cutting down bisection by giving more parameters to bisect start

You can further cut down the number of trials, if you know what part of the tree is involved in the problem you are tracking down, by specifying pathspec parameters when issuing the bisect start command:

```
$ git bisect start -- arch/i386 include/asm-i386
```

If you know beforehand more than one good commit, you can narrow the bisect space down by specifying all of the good commits immediately after the bad commit when issuing the bisect start command:

```
$ git bisect start v2.6.20-rc6 v2.6.20-rc4 v2.6.20-rc1 --
                   # v2.6.20-rc6 is bad
                   # v2.6.20-rc4 and v2.6.20-rc1 are good
```
