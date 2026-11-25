---
title: "git git-reset"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-reset
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-reset."
relates_to:
  - by-subject/git/general/git-git-reset-2.md
---

# git git-reset

> Source: https://git-scm.com/docs/git-reset · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-reset.

## NAME

git-reset - Set HEAD or the index to a known state

## SYNOPSIS

```
git reset [--soft | --mixed [-N] | --hard | --merge | --keep] [-q] [<commit>]
git reset [-q] [<tree-ish>] [--] <pathspec>…​
git reset [-q] [--pathspec-from-file=<file> [--pathspec-file-nul]] [<tree-ish>]
git reset (--patch | -p) [<tree-ish>] [--] [<pathspec>…​]
```

## DESCRIPTION

git reset does either of the following:

1.

git reset [<mode>] <commit> changes which commit HEAD points to. This makes it possible to undo various Git operations, for example commit, merge, rebase, and pull.
1.

When you specify files or directories or pass --patch, git reset updates the staged version of the specified files.

  git reset [<mode>] [<commit>]

Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. Before the operation, ORIG_HEAD is set to the tip of the current branch.

The <mode> must be one of the following (default --mixed):

  --mixed

Leave your working directory unchanged. Update the index to match the new HEAD, so nothing will be staged.

If -N is specified, mark removed paths as intent-to-add (see [git-add[1] ](/docs/git-add)).   --soft

Leave your working tree files and the index unchanged. For example, if you have no staged changes, you can use git reset --soft HEAD~5; git commit to combine the last 5 commits into 1 commit. This works even with changes in the working tree, which are left untouched, but such usage can lead to confusion.  --hard

Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. Update the index to match the new HEAD, so nothing will be staged.  --merge

Reset the index and update the files in the working tree that are different between <commit> and HEAD, but keep those which are different between the index and working tree (i.e. which have changes which have not been added). Mainly exists to reset unmerged index entries, like those left behind by git am -3 or git switch -m in certain situations. If a file that is different between <commit> and the index has unstaged changes, reset is aborted.  --keep

## DESCRIPTION (cont. 1)

Resets index entries and updates files in the working tree that are different between <commit> and HEAD. If a file that is different between <commit> and HEAD has local changes, reset is aborted.  --recurse-submodules  --no-recurse-submodules

When the working tree is updated, using --recurse-submodules will also recursively reset the working tree of all active submodules according to the commit recorded in the superproject, also setting the submodules' HEAD to be detached at that commit.       git reset [-q] [<tree-ish>] [--] <pathspec>...  git reset [-q] [--pathspec-from-file=<file> [--pathspec-file-nul] ] [<tree-ish>]

For all specified files or directories, set the staged version to the version from the given commit or tree (which defaults to HEAD).

This means that git reset <pathspec> is the opposite of git add <pathspec>: it unstages all changes to the specified file(s) or directories. This is equivalent to git restore --staged <pathspec>....

In this mode, git reset updates only the index (without updating the HEAD or working tree files). If you want to update the files as well as the index entries, use [git-restore[1] ](/docs/git-restore).   git reset (--patch | -p) [<tree-ish>] [--] [<pathspec>...]

Interactively select changes from the difference between the index and the specified commit or tree (which defaults to HEAD). The index is modified using the chosen changes.

This means that git reset -p is the opposite of git add -p, i.e. you can use it to selectively unstage changes. See the "Interactive Mode" section of [git-add[1] ](/docs/git-add) to learn how to use the --patch option.

See "Reset, restore and revert" in [git[1] ](/docs/git) for the differences between the three commands.
