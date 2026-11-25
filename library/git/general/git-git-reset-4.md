---
title: "git git-reset: EXAMPLES (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-reset
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-reset: EXAMPLES (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-reset.md
  - by-subject/git/general/git-git-reset-3.md
  - by-subject/git/general/git-git-reset-5.md
---

# git git-reset

> Source: https://git-scm.com/docs/git-reset · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-reset: EXAMPLES (cont. 3).

## EXAMPLES (cont. 3)

Suppose you are working on something and you commit it, and then you continue working a bit more, but now you think that what you have in your working tree should be in another branch that has nothing to do with what you committed previously. You can start a new branch and reset it while keeping the changes in your working tree.

```
$ git tag start
$ git switch -c branch1
$ edit
$ git commit ...                            (1)
$ edit
$ git switch -c branch2                     (2)
$ git reset --keep start                    (3)
```

1.

This commits your first edits in branch1.
1.

In the ideal world, you could have realized that the earlier commit did not belong to the new topic when you created and switched to branch2 (i.e. git switch -c branch2 start), but nobody is perfect.
1.

But you can use reset --keep to remove the unwanted commit after you switched to branch2.     Split a commit apart into a sequence of commits

Suppose that you have created lots of logically separate changes and committed them together. Then, later you decide that it might be better to have each logical chunk associated with its own commit. You can use git reset to rewind history without changing the contents of your local files, and then successively use git add -p to interactively select which hunks to include into each commit, using git commit -c to pre-populate the commit message.

```
$ git reset -N HEAD^                        (1)
$ git add -p                                (2)
$ git diff --cached                         (3)
$ git commit -c HEAD@{1}                    (4)
...                                         (5)
$ git add ...                               (6)
$ git diff --cached                         (7)
$ git commit ...                            (8)
```

1.

## EXAMPLES (cont. 4)

First, reset the history back one commit so that we remove the original commit, but leave the working tree with all the changes. The -N ensures that any new files added with HEAD are still marked so that git add -p will find them.
1.

Next, we interactively select diff hunks to add using the git add -p facility. This will ask you about each diff hunk in sequence and you can use simple commands such as "yes, include this", "No don’t include this" or even the very powerful "edit" facility.
1.

Once satisfied with the hunks you want to include, you should verify what has been prepared for the first commit by using git diff --cached. This shows all the changes that have been moved into the index and are about to be committed.
1.

Next, commit the changes stored in the index. The -c option specifies to pre-populate the commit message from the original message that you started with in the first commit. This is helpful to avoid retyping it. The HEAD@{1} is a special notation for the commit that HEAD used to be at prior to the original reset commit (1 change ago). See [git-reflog[1] ](/docs/git-reflog) for more details. You may also use any other valid commit reference.
1.

You can repeat steps 2-4 multiple times to break the original code into any number of commits.
1.

Now you’ve split out many of the changes into their own commits, and might no longer use the patch mode of git add, in order to select all remaining uncommitted changes.
1.

Once again, check to verify that you’ve included what you want to. You may also wish to verify that git diff doesn’t show any remaining changes to be committed later.
1.

And finally create the final commit.
