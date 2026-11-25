---
title: "git gitworkflows"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitworkflows
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitworkflows."
relates_to:
  - by-subject/git/general/git-gitworkflows-2.md
---

# git gitworkflows

> Source: https://git-scm.com/docs/gitworkflows · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitworkflows.

## NAME

gitworkflows - An overview of recommended workflows with Git

## SYNOPSIS

```
git *
```

## DESCRIPTION

This document attempts to write down and motivate some of the workflow elements used for git.git itself. Many ideas apply in general, though the full workflow is rarely required for smaller projects with fewer people involved.

We formulate a set of rules for quick reference, while the prose tries to motivate each of them. Do not always take them literally; you should value good reasons for your actions higher than manpages such as this one.

## SEPARATE CHANGES

As a general rule, you should try to split your changes into small logical steps, and commit each of them. They should be consistent, working independently of any later commits, pass the test suite, etc. This makes the review process much easier, and the history much more useful for later inspection and analysis, for example with [git-blame[1] ](/docs/git-blame) and [git-bisect[1] ](/docs/git-bisect).

To achieve this, try to split your work into small steps from the very beginning. It is always easier to squash a few commits together than to split one big commit into several. Don’t be afraid of making too small or imperfect steps along the way. You can always go back later and edit the commits with git rebase --interactive before you publish them. You can use git stash push --keep-index to run the test suite independent of other uncommitted changes; see the EXAMPLES section of [git-stash[1] ](/docs/git-stash).

## MANAGING BRANCHES

There are two main tools that can be used to include changes from one branch on another: [git-merge[1] ](/docs/git-merge) and [git-cherry-pick[1] ](/docs/git-cherry-pick).

Merges have many advantages, so we try to solve as many problems as possible with merges alone. Cherry-picking is still occasionally useful; see "Merging upwards" below for an example.

Most importantly, merging works at the branch level, while cherry-picking works at the commit level. This means that a merge can carry over the changes from 1, 10, or 1000 commits with equal ease, which in turn means the workflow scales much better to a large number of contributors (and contributions). Merges are also easier to understand because a merge commit is a "promise" that all changes from all its parents are now included.

There is a tradeoff of course: merges require a more careful branch management. The following subsections discuss the important points.

## Graduation

As a given feature goes from experimental to stable, it also "graduates" between the corresponding branches of the software. git.git uses the following integration branches:

-

maint tracks the commits that should go into the next "maintenance release", i.e., update of the last released stable version;
-

master tracks the commits that should go into the next release;
-

next is intended as a testing branch for topics being tested for stability for master.

There is a fourth official branch that is used slightly differently:

-

seen (patches seen by the maintainer) is an integration branch for things that are not quite ready for inclusion yet (see "Integration Branches" below).

Each of the four branches is usually a direct descendant of the one above it.

Conceptually, the feature enters at an unstable branch (usually next or seen), and "graduates" to master for the next release once it is considered stable enough.

## Merging upwards

The "downwards graduation" discussed above cannot be done by actually merging downwards, however, since that would merge all changes on the unstable branch into the stable one. Hence the following:

Rule: Merge upwards

Always commit your fixes to the oldest supported branch that requires them. Then (periodically) merge the integration branches upwards into each other.

This gives a very controlled flow of fixes. If you notice that you have applied a fix to e.g. master that is also required in maint, you will need to cherry-pick it (using [git-cherry-pick[1] ](/docs/git-cherry-pick)) downwards. This will happen a few times and is nothing to worry about unless you do it very frequently.
