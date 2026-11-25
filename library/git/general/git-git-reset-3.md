---
title: "git git-reset: EXAMPLES (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-reset
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-reset: EXAMPLES (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-reset.md
  - by-subject/git/general/git-git-reset-2.md
  - by-subject/git/general/git-git-reset-4.md
---

# git git-reset

> Source: https://git-scm.com/docs/git-reset · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-reset: EXAMPLES (cont. 1).

## EXAMPLES (cont. 1)

Switch to topic/wip branch and keep working.     Undo commits permanently

```
$ git commit ...
$ git reset --hard HEAD~3   (1)
```

1.

The last three commits (HEAD, HEAD^, and HEAD~2) were bad and you do not want to ever see them again. Do not do this if you have already given these commits to somebody else. (See the "RECOVERING FROM UPSTREAM REBASE" section in [git-rebase[1] ](/docs/git-rebase) for the implications of doing so.)     Undo a merge or pull

```
$ git pull                         (1)
Auto-merging nitfol
CONFLICT (content): Merge conflict in nitfol
Automatic merge failed; fix conflicts and then commit the result.
$ git reset --hard                 (2)
$ git pull . topic/branch          (3)
Updating from 41223... to 13134...
Fast-forward
$ git reset --hard ORIG_HEAD       (4)
```

1.

Try to update from the upstream resulted in a lot of conflicts; you were not ready to spend a lot of time merging right now, so you decide to do that later.
1.

"pull" has not made merge commit, so git reset --hard which is a synonym for git reset --hard HEAD clears the mess from the index file and the working tree.
1.

Merge a topic branch into the current branch, which resulted in a fast-forward.
1.

But you decided that the topic branch is not ready for public consumption yet. "pull" or "merge" always leaves the original tip of the current branch in ORIG_HEAD, so resetting hard to it brings your index file and the working tree back to that state, and resets the tip of the branch to that commit.     Undo a merge or pull inside a dirty working tree

```
$ git pull                         (1)
Auto-merging nitfol
Merge made by recursive.
 nitfol                |   20 +++++----
 ...
$ git reset --merge ORIG_HEAD      (2)
```

1.

Even if you may have local modifications in your working tree, you can safely say git pull when you know that the change in the other branch does not overlap with them.
1.

## EXAMPLES (cont. 2)

After inspecting the result of the merge, you may find that the change in the other branch is unsatisfactory. Running git reset --hard ORIG_HEAD will let you go back to where you were, but it will discard your local changes, which you do not want. git reset --merge keeps your local changes.     Interrupted workflow

Suppose you are interrupted by an urgent fix request while you are in the middle of a large change. The files in your working tree are not in any shape to be committed yet, but you need to get to the other branch for a quick bugfix.

```
$ git switch feature  ;# you were working in "feature" branch and
$ work work work      ;# got interrupted
$ git commit -a -m "snapshot WIP"                 (1)
$ git switch master
$ fix fix fix
$ git commit ;# commit with real log
$ git switch feature
$ git reset --soft HEAD^ ;# go back to WIP state  (2)
$ git reset                                       (3)
```

1.

This commit will get blown away so a throw-away log message is OK.
1.

This removes the WIP commit from the commit history, and sets your working tree to the state just before you made that snapshot.
1.

At this point the index file still has all the WIP changes you committed as snapshot WIP. This updates the index to show your WIP files as uncommitted.

See also [git-stash[1] ](/docs/git-stash).      Reset a single file in the index

Suppose you have added a file to your index, but later decide you do not want to add it to your commit. You can remove the file from the index while keeping your changes with git reset.

```
$ git reset -- frotz.c                      (1)
$ git commit -m "Commit files in index"     (2)
$ git add frotz.c                           (3)
```

1.

This removes the file from the index while keeping it in the working directory.
1.

This commits all other changes in the index.
1.

Adds the file to the index again.     Keep changes in working tree while discarding some previous commits
