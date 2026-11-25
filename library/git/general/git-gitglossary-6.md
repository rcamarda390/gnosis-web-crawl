---
title: "git gitglossary: DESCRIPTION (cont. 10)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitglossary
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitglossary: DESCRIPTION (cont. 10)."
relates_to:
  - by-subject/git/general/git-gitglossary.md
  - by-subject/git/general/git-gitglossary-5.md
  - by-subject/git/general/git-gitglossary-7.md
---

# git gitglossary

> Source: https://git-scm.com/docs/gitglossary · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitglossary: DESCRIPTION (cont. 10).

## DESCRIPTION (cont. 10)

The action of recursively dereferencing a tag object.  pickaxe

The term pickaxe refers to an option to the diffcore routines that help select changes that add or delete a given text string. With the --pickaxe-all option, it can be used to view the full changeset that introduced or removed, say, a particular line of text. See [git-diff[1] ](/docs/git-diff).  plumbing

Cute name for core Git.  porcelain

Cute name for programs and program suites depending on core Git, presenting a high level access to core Git. Porcelains expose more of a SCM interface than the plumbing.  per-worktree ref

Refs that are per-worktree, rather than global. This is presently only HEAD and any refs that start with refs/bisect/, but might later include other unusual refs.  pseudoref

A ref that has different semantics than normal refs. These refs can be read via normal Git commands, but cannot be written to by commands like [git-update-ref[1] ](/docs/git-update-ref).

The following pseudorefs are known to Git:

-

FETCH_HEAD is written by [git-fetch[1] ](/docs/git-fetch) or [git-pull[1] ](/docs/git-pull). It may refer to multiple object IDs. Each object ID is annotated with metadata indicating where it was fetched from and its fetch status.
-

MERGE_HEAD is written by [git-merge[1] ](/docs/git-merge) when resolving merge conflicts. It contains all commit IDs which are being merged.     pull

Pulling a branch means to fetch it and merge it. See also [git-pull[1] ](/docs/git-pull).  push

## DESCRIPTION (cont. 11)

Pushing a branch means to get the branch’s head ref from a remote repository, find out if it is an ancestor to the branch’s local head ref, and in that case, putting all objects, which are reachable from the local head ref, and which are missing from the remote repository, into the remote object database, and updating the remote head ref. If the remote head is not an ancestor to the local head, the push fails.  reachable

All of the ancestors of a given commit are said to be "reachable" from that commit. More generally, one object is reachable from another if we can reach the one from the other by a chain that follows tags to whatever they tag, commits to their parents or trees, and trees to the trees or blobs that they contain.  reachability bitmaps

Reachability bitmaps store information about the reachability of a selected set of commits in a packfile, or a multi-pack index (MIDX), to speed up object search. The bitmaps are stored in a ".bitmap" file. A repository may have at most one bitmap file in use. The bitmap file may belong to either one pack, or the repository’s multi-pack index (if it exists).  rebase

To reapply a series of changes from a branch to a different base, and reset the head of that branch to the result.  ref

A name that points to an object name or another ref (the latter is called a symbolic ref). For convenience, a ref can sometimes be abbreviated when used as an argument to a Git command; see [gitrevisions[7] ](/docs/gitrevisions) for details. Refs are stored in the repository.
