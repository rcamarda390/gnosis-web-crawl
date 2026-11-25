---
title: "git gitglossary"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitglossary
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitglossary."
relates_to:
  - by-subject/git/general/git-gitglossary-2.md
---

# git gitglossary

> Source: https://git-scm.com/docs/gitglossary · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitglossary.

## NAME

gitglossary - A Git Glossary

## SYNOPSIS

*

## DESCRIPTION

  alternate object database

Via the alternates mechanism, a repository can inherit part of its object database from another object database, which is called an "alternate".  bare repository

A bare repository is normally an appropriately named directory with a .git suffix that does not have a locally checked-out copy of any of the files under revision control. That is, all of the Git administrative and control files that would normally be present in the hidden .git sub-directory are directly present in the repository.git directory instead, and no other files are present and checked out. Usually publishers of public repositories make bare repositories available.  blob object

Untyped object, e.g. the contents of a file.  branch

A "branch" is a line of development. The most recent commit on a branch is referred to as the tip of that branch. The tip of the branch is referenced by a branch head, which moves forward as additional development is done on the branch. A single Git repository can track an arbitrary number of branches, but your working tree is associated with just one of them (the "current" or "checked out" branch), and HEAD points to that branch.  cache

Obsolete for: index.  chain

A list of objects, where each object in the list contains a reference to its successor (for example, the successor of a commit could be one of its parents).  changeset

BitKeeper/cvsps speak for "commit". Since Git does not store changes, but states, it really does not make sense to use the term "changesets" with Git.  checkout

## DESCRIPTION (cont. 1)

The action of updating all or part of the working tree with a tree object or blob from the object database, and updating the index and HEAD if the whole working tree has been pointed at a new branch.  cherry-picking

In SCM jargon, "cherry pick" means to choose a subset of changes out of a series of changes (typically commits) and record them as a new series of changes on top of a different codebase. In Git, this is performed by the "git cherry-pick" command to extract the change introduced by an existing commit and to record it based on the tip of the current branch as a new commit.  clean

A working tree is clean, if it corresponds to the revision referenced by the current head. Also see "dirty".  commit

As a noun: A single point in the Git history; the entire history of a project is represented as a set of interrelated commits. The word "commit" is often used by Git in the same places other revision control systems use the words "revision" or "version". Also used as a short hand for commit object.

As a verb: The action of storing a new snapshot of the project’s state in the Git history, by creating a new commit representing the current state of the index and advancing HEAD to point at the new commit.   commit graph concept, representations and usage

A synonym for the DAG structure formed by the commits in the object database, referenced by branch tips, using their chain of linked commits. This structure is the definitive commit graph. The graph can be represented in other ways, e.g. the "commit-graph" file.  commit-graph file
