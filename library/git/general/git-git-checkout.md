---
title: "git git-checkout"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-checkout
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-checkout."
relates_to:
  - by-subject/git/general/git-git-checkout-2.md
---

# git git-checkout

> Source: https://git-scm.com/docs/git-checkout · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-checkout.

## NAME

git-checkout - Switch branches or restore working tree files

## SYNOPSIS

```
git checkout [-q] [-f] [-m] [<branch>]
git checkout [-q] [-f] [-m] --detach [<branch>]
git checkout [-q] [-f] [-m] [--detach] <commit>
git checkout [-q] [-f] [-m] [[-b|-B|--orphan] <new-branch>] [<start-point>]
git checkout <tree-ish> [--] <pathspec>…​
git checkout <tree-ish> --pathspec-from-file=<file> [--pathspec-file-nul]
git checkout [-f|--ours|--theirs|-m|--conflict=<style>] [--] <pathspec>…​
git checkout [-f|--ours|--theirs|-m|--conflict=<style>] --pathspec-from-file=<file> [--pathspec-file-nul]
git checkout (-p|--patch) [<tree-ish>] [--] [<pathspec>…​]
```

## DESCRIPTION

git checkout has two main modes:

1.

Switch branches, with git checkout <branch>
1.

Restore a different version of a file, for example with git checkout <commit> <filename> or git checkout <filename>

See ARGUMENT DISAMBIGUATION below for how Git decides which one to do.

  git checkout [<branch>]

Switch to <branch>. This sets the current branch to <branch> and updates the files in your working directory. The checkout will fail if there are uncommitted changes to any files where <branch> and your current commit have different content. Uncommitted changes will otherwise be kept.

If <branch> is not found but there does exist a tracking branch in exactly one remote (call it <remote>) with a matching name and --no-guess is not specified, treat as equivalent to

```
$ git checkout -b <branch> --track <remote>/<branch>
```

Running git checkout without specifying a branch has no effect except to print out the tracking information for the current branch.   git checkout -b <new-branch> [<start-point>]

Create a new branch named <new-branch>, start it at <start-point> (defaults to the current commit), and check out the new branch. You can use the --track or --no-track options to set the branch’s upstream tracking information.

This will fail if there’s an error checking out <new-branch>, for example if checking out the <start-point> commit would overwrite your uncommitted changes.   git checkout -B <branch> [<start-point>]

The same as -b, except that if the branch already exists it resets <branch> to the start point instead of failing.  git checkout --detach [<branch>]  git checkout [--detach] <commit>

The same as git checkout <branch>, except that instead of pointing HEAD at the branch, it points HEAD at the commit ID. See the "DETACHED HEAD" section below for more.

Omitting <branch> detaches HEAD at the tip of the current branch.   git checkout <tree-ish> [--] <pathspec>...  git checkout <tree-ish> --pathspec-from-file=<file> [--pathspec-file-nul]

## DESCRIPTION (cont. 1)

Replace the specified files and/or directories with the version from the given commit or tree and add them to the index (also known as "staging area").

For example, git checkout main file.txt will replace file.txt with the version from main.   git checkout [-f|--ours|--theirs|-m|--conflict=<style>] [--] <pathspec>...  git checkout [-f|--ours|--theirs|-m|--conflict=<style>] --pathspec-from-file=<file> [--pathspec-file-nul]

Replace the specified files and/or directories with the version from the index.

For example, if you check out a commit, edit file.txt, and then decide those changes were a mistake, git checkout file.txt will discard any unstaged changes to file.txt.

This will fail if the file has a merge conflict and you haven’t yet run git add file.txt (or something equivalent) to mark it as resolved. You can use -f to ignore the unmerged files instead of failing, use --ours or --theirs to replace them with the version from a specific side of the merge, or use -m to replace them with the original conflicted merge result.   git checkout (-p|--patch) [<tree-ish>] [--] [<pathspec>...]

This is similar to the previous two modes, but lets you use the interactive interface to show the "diff" output and choose which hunks to use in the result. See below for the description of --patch option.
