---
title: "git git-commit"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-commit
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-commit."
relates_to:
  - by-subject/git/general/git-git-commit-2.md
---

# git git-commit

> Source: https://git-scm.com/docs/git-commit · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-commit.

## NAME

git-commit - Record changes to the repository

## SYNOPSIS

```
git commit [-a | --interactive | --patch] [-s] [-v] [-u[<mode>]] [--amend]
	   [--dry-run] <commit>_ | --fixup [(amend|reword):"><commit>]
	   [-F <file> | -m <msg>] [--reset-author] [--allow-empty]
	   [--allow-empty-message] [--no-verify] [-e] [--author=<author>]
	   [--date=<date>] [--cleanup=<mode>] [--[no-]status]
	   [-i | -o] [--pathspec-from-file=<file> [--pathspec-file-nul]]
	   [(--trailer <token>[(=|:)<value>])…​] [-S[<keyid>]]
	   [--] [<pathspec>…​]
```

## DESCRIPTION

Create a new commit containing the current contents of the index and the given log message describing the changes. The new commit is a direct child of HEAD, usually the tip of the current branch, and the branch is updated to point to it (unless no branch is associated with the working tree, in which case HEAD is "detached" as described in [git-checkout[1] ](/docs/git-checkout)).

The content to be committed can be specified in several ways:

1.

by using [git-add[1] ](/docs/git-add) to incrementally "add" changes to the index before using the commit command (Note: even modified files must be "added");
1.

by using [git-rm[1] ](/docs/git-rm) to remove files from the working tree and the index, again before using the commit command;
1.

by listing files as arguments to the commit command (without --interactive or --patch switch), in which case the commit will ignore changes staged in the index, and instead record the current content of the listed files (which must already be known to Git);
1.

by using the -a switch with the commit command to automatically "add" changes from all known files (i.e. all files that are already listed in the index) and to automatically "rm" files in the index that have been removed from the working tree, and then perform the actual commit;
1.

by using the --interactive or --patch switches with the commit command to decide one by one which files or hunks should be part of the commit in addition to contents in the index, before finalizing the operation. See the “Interactive Mode” section of [git-add[1] ](/docs/git-add) to learn how to operate these modes.

The --dry-run option can be used to obtain a summary of what is included by any of the above for the next commit by giving the same set of parameters (options and paths).

If you make a commit and then find a mistake immediately after that, you can recover from it with git reset.

## OPTIONS

  -a  --all

Automatically stage files that have been modified and deleted, but new files you have not told Git about are not affected.  -p  --patch

Use the interactive patch selection interface to choose which changes to commit. See [git-add[1] ](/docs/git-add) for details.  -U<n>  --unified=<n>

Generate diffs with <n> lines of context. The number of context lines defaults to diff.context or 3 if the configuration variable is unset. (-U without <n> is silently accepted as a synonym for -p due to a historical accident).  --inter-hunk-context=<n>

Show the context between diff hunks, up to the specified <number> of lines, thereby fusing hunks that are close to each other. Defaults to diff.interHunkContext or 0 if the config option is unset.  -C <commit>  --reuse-message=<commit>

Take an existing <commit> object, and reuse the log message and the authorship information (including the timestamp) when creating the commit.  -c <commit>  --reedit-message=<commit>

Like -C, but with -c the editor is invoked, so that the user can further edit the commit message.  --fixup=[(amend|reword):]<commit>

Create a new commit which "fixes up" <commit> when applied with git rebase --autosquash. Plain --fixup=<commit> creates a "fixup!" commit which changes the content of <commit> but leaves its log message untouched. --fixup=amend:<commit> is similar but creates an "amend!" commit which also replaces the log message of <commit> with the log message of the "amend!" commit. --fixup=reword:<commit> creates an "amend!" commit which replaces the log message of <commit> with its own log message but makes no changes to the content of <commit>.
