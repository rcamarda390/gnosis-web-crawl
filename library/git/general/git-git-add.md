---
title: "git git-add"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-add
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-add."
relates_to:
  - by-subject/git/general/git-git-add-2.md
---

# git git-add

> Source: https://git-scm.com/docs/git-add · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-add.

## NAME

git-add - Add file contents to the index

## SYNOPSIS

```
git add [--verbose | -v] [--dry-run | -n] [--force | -f] [--interactive | -i] [--patch | -p]
	[--edit | -e] [--[no-]all | -A | --[no-]ignore-removal | [--update | -u]] [--sparse]
	[--intent-to-add | -N] [--refresh] [--ignore-errors] [--ignore-missing] [--renormalize]
	[--resolved] [--chmod=(+|-)x] [--pathspec-from-file=<file> [--pathspec-file-nul]]
	[--] [<pathspec>…​]
```

## DESCRIPTION

Add contents of new or changed files to the index. The "index" (also known as the "staging area") is what you use to prepare the contents of the next commit.

When you run git commit without any other arguments, it will only commit staged changes. For example, if you’ve edited file.c and want to commit your changes to that file, you can run:

```
git add file.c
git commit
```

You can also add only part of your changes to a file with git add -p.

This command can be performed multiple times before a commit. It only adds the content of the specified file(s) at the time the add command is run; if you want subsequent changes included in the next commit, then you must run git add again to add the new content to the index.

The git status command can be used to obtain a summary of which files have changes that are staged for the next commit.

The git add command will not add ignored files by default. You can use the --force option to add ignored files. If you specify the exact filename of an ignored file, git add will fail with a list of ignored files. Otherwise it will silently ignore the file.

Please see [git-commit[1] ](/docs/git-commit) for alternative ways to add content to a commit.

## OPTIONS

  <pathspec>...

Files to add content from. Fileglobs (e.g. *.c) can be given to add all matching files. Also a leading directory name (e.g. dir to add dir/file1 and dir/file2) can be given to update the index to match the current state of the directory as a whole (e.g. specifying dir will record not just a file dir/file1 modified in the working tree, a file dir/file2 added to the working tree, but also a file dir/file3 removed from the working tree). Note that older versions of Git used to ignore removed files; use --no-all option if you want to add modified or new files but ignore removed ones.

For more details about the <pathspec> syntax, see the pathspec entry in [gitglossary[7] ](/docs/gitglossary).   -n  --dry-run

Don’t actually add the file(s), just show if they exist and/or will be ignored.  -v  --verbose

Be verbose.  -f  --force

Allow adding otherwise ignored files. The option is also used when submodule.<name>.ignore=all is set, but you want to stage an update of the submodule. The path to the submodule must be explicitly specified.  --sparse

Allow updating index entries outside of the sparse-checkout cone. Normally, git add refuses to update index entries whose paths do not fit within the sparse-checkout cone, since those files might be removed from the working tree without warning. See [git-sparse-checkout[1] ](/docs/git-sparse-checkout) for more details.  -i  --interactive

Add modified contents in the working tree interactively to the index. Optional path arguments may be supplied to limit operation to a subset of the working tree. See “Interactive mode” for details.  -p  --patch

Interactively choose hunks of patch between the index and the work tree and add them to the index. This gives the user a chance to review the difference before adding modified contents to the index.
