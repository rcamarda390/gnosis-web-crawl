---
title: "git gitrevisions"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitrevisions
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitrevisions."
relates_to:
  - by-subject/git/general/git-gitrevisions-2.md
---

# git gitrevisions

> Source: https://git-scm.com/docs/gitrevisions · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitrevisions.

## NAME

gitrevisions - Specifying revisions and ranges for Git

## SYNOPSIS

gitrevisions

## DESCRIPTION

Many Git commands take revision parameters as arguments. Depending on the command, they denote a specific commit or, for commands which walk the revision graph (such as [git-log[1] ](/docs/git-log)), all commits which are reachable from that commit. For commands that walk the revision graph one can also specify a range of revisions explicitly.

In addition, some Git commands (such as [git-show[1] ](/docs/git-show) and [git-push[1] ](/docs/git-push)) can also take revision parameters which denote other objects than commits, e.g. blobs ("files") or trees ("directories of files").

## SPECIFYING REVISIONS

A revision parameter <rev> typically, but not necessarily, names a commit object. It uses what is called an extended SHA-1 syntax. Here are various ways to spell object names. The ones listed near the end of this list name trees and blobs contained in a commit.

|    Note  |   This document shows the "raw" syntax as seen by git. The shell and other UIs might require additional quoting to protect special characters and to avoid word splitting.  |

  <sha1>, e.g. dae86e1950b1277e545cee180551750029cfe735, dae86e

The full SHA-1 object name (40-byte hexadecimal string), or a leading substring that is unique within the repository. E.g. dae86e1950b1277e545cee180551750029cfe735 and dae86e both name the same commit object if there is no other object in your repository whose object name starts with dae86e.  <describeOutput>, e.g. v1.7.4.2-679-g3bee7fb

Output from git describe; i.e. a closest tag, optionally followed by a dash and a number of commits, followed by a dash, a g, and an abbreviated object name.  <refname>, e.g. master, heads/master, refs/heads/master

A symbolic ref name. E.g. master typically means the commit object referenced by refs/heads/master. If you happen to have both heads/master and tags/master, you can explicitly say heads/master to tell Git which one you mean. When ambiguous, a <refname> is disambiguated by taking the first match in the following rules:

1.

If $GIT_DIR/<refname> exists, that is what you mean (this is usually useful only for HEAD, FETCH_HEAD, ORIG_HEAD, MERGE_HEAD, REBASE_HEAD, REVERT_HEAD, CHERRY_PICK_HEAD, BISECT_HEAD and AUTO_MERGE);
1.

otherwise, refs/<refname> if it exists;
1.

otherwise, refs/tags/<refname> if it exists;
1.

otherwise, refs/heads/<refname> if it exists;
1.

otherwise, refs/remotes/<refname> if it exists;
1.

otherwise, refs/remotes/<refname>/HEAD if it exists.

  HEAD

names the commit on which you based the changes in the working tree.  FETCH_HEAD

## SPECIFYING REVISIONS (cont. 1)

records the branch which you fetched from a remote repository with your last git fetch invocation.  ORIG_HEAD

is created by commands that move your HEAD in a drastic way (git am, git merge, git rebase, git reset), to record the position of the HEAD before their operation, so that you can easily change the tip of the branch back to the state before you ran them.  MERGE_HEAD

records the commit(s) which you are merging into your branch when you run git merge.  REBASE_HEAD

during a rebase, records the commit at which the operation is currently stopped, either because of conflicts or an edit command in an interactive rebase.  REVERT_HEAD

records the commit which you are reverting when you run git revert.  CHERRY_PICK_HEAD

records the commit which you are cherry-picking when you run git cherry-pick.  BISECT_HEAD

records the current commit to be tested when you run git bisect --no-checkout.  AUTO_MERGE

records a tree object corresponding to the state the ort merge strategy wrote to the working tree when a merge operation resulted in conflicts.

Note that any of the refs/* cases above may come either from the $GIT_DIR/refs directory or from the $GIT_DIR/packed-refs file. While the ref name encoding is unspecified, UTF-8 is preferred as some output processing may assume ref names in UTF-8.   @

@ alone is a shortcut for HEAD.  [<refname>]@{<date>}, e.g. master@{yesterday}, HEAD@{5 minutes ago}
