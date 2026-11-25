---
title: "git gitglossary: DESCRIPTION (cont. 16)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitglossary
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitglossary: DESCRIPTION (cont. 16)."
relates_to:
  - by-subject/git/general/git-gitglossary.md
  - by-subject/git/general/git-gitglossary-8.md
---

# git gitglossary

> Source: https://git-scm.com/docs/gitglossary · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitglossary: DESCRIPTION (cont. 16).

## DESCRIPTION (cont. 16)

A tree object or an object that can be recursively dereferenced to a tree object. Dereferencing a commit object yields the tree object corresponding to the revision's top directory. The following are all tree-ishes: a commit-ish, a tree object, a tag object that points to a tree object, a tag object that points to a tag object that points to a tree object, etc.  unborn

The HEAD can point at a branch that does not yet exist and that does not have any commit on it yet, and such a branch is called an unborn branch. The most typical way users encounter an unborn branch is by creating a repository anew without cloning from elsewhere. The HEAD would point at the main (or master, depending on your configuration) branch that is yet to be born. Also some operations can get you on an unborn branch with their orphan option.  unmerged index

An index which contains unmerged index entries.  unreachable object

An object which is not reachable from a branch, tag, or any other reference.  upstream branch

The default branch that is merged into the branch in question (or the branch in question is rebased onto). It is configured via branch.<name>.remote and branch.<name>.merge. If the upstream branch of A is origin/B sometimes we say "A is tracking origin/B".  working tree

The tree of actual checked out files. The working tree normally contains the contents of the HEAD commit’s tree, plus any local changes that you have made but not yet committed.  worktree

## DESCRIPTION (cont. 17)

A repository can have zero (i.e. bare repository) or one or more worktrees attached to it. One "worktree" consists of a "working tree" and repository metadata, most of which are shared among other worktrees of a single repository, and some of which are maintained separately per worktree (e.g. the index, HEAD and pseudorefs like MERGE_HEAD, per-worktree refs and per-worktree configuration file).

## SEE ALSO

[gitdatamodel[7] ](/docs/gitdatamodel), [gittutorial[7] ](/docs/gittutorial), [gittutorial-2[7] ](/docs/gittutorial-2), [gitcvs-migration[7] ](/docs/gitcvs-migration), [giteveryday[7] ](/docs/giteveryday), [The Git User’s Manual](https://git-scm.com/docs/user-manual)

## GIT

Part of the [git[1] ](/docs/git) suite

### gitglossary
