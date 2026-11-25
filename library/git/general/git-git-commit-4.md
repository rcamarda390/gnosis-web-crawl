---
title: "git git-commit: OPTIONS (cont. 5)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-commit
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-commit: OPTIONS (cont. 5)."
relates_to:
  - by-subject/git/general/git-git-commit.md
  - by-subject/git/general/git-git-commit-3.md
  - by-subject/git/general/git-git-commit-5.md
---

# git git-commit

> Source: https://git-scm.com/docs/git-commit · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-commit: OPTIONS (cont. 5).

## OPTIONS (cont. 5)

Let the user further edit the message taken from <file> with -F <file>, command line with -m <message>, and from <commit> with -C <commit>.  --no-edit

Use the selected commit message without launching an editor. For example, git commit --amend --no-edit amends a commit without changing its commit message.  --amend

Replace the tip of the current branch by creating a new commit. The recorded tree is prepared as usual (including the effect of the -i and -o options and explicit pathspec), and the message from the original commit is used as the starting point, instead of an empty message, when no other message is specified from the command line via options such as -m, -F, -c, etc. The new commit has the same parents and author as the current one (the --reset-author option can countermand this).

It is a rough equivalent for:

```
	$ git reset --soft HEAD^
	$ ... do something else to come up with the right tree ...
	$ git commit -c ORIG_HEAD
```

but can be used to amend a merge commit.

You should understand the implications of rewriting history if you amend a commit that has already been published. (See the "RECOVERING FROM UPSTREAM REBASE" section in [git-rebase[1] ](/docs/git-rebase).)   --no-post-rewrite

Bypass the post-rewrite hook.  -i  --include

Before making a commit out of staged contents so far, stage the contents of paths given on the command line as well. This is usually not what you want unless you are concluding a conflicted merge.  -o  --only

## OPTIONS (cont. 6)

Make a commit by taking the updated working tree contents of the paths specified on the command line, disregarding any contents that have been staged for other paths. This is the default mode of operation of git commit if any paths are given on the command line, in which case this option can be omitted. If this option is specified together with --amend, then no paths need to be specified, which can be used to amend the last commit without committing changes that have already been staged. If used together with --allow-empty paths are also not required, and an empty commit will be created.  --pathspec-from-file=<file>

Pass pathspec in <file> instead of commandline args. If <file> is exactly - then standard input is used. Pathspec elements are separated by LF or CR/LF. Pathspec elements can be quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)). See also --pathspec-file-nul and global --literal-pathspecs.  --pathspec-file-nul

Only meaningful with --pathspec-from-file. Pathspec elements are separated with NUL character and all other characters are taken literally (including newlines and quotes).  -u[<mode>]  --untracked-files[=<mode>]

Show untracked files.

The <mode> parameter is optional (defaults to all), and is used to specify the handling of untracked files; when -u is not used, the default is normal, i.e. show untracked files and directories.

The possible options are:

  no

Show no untracked files  normal

Shows untracked files and directories  all

Also shows individual files in untracked directories.

All usual spellings for Boolean value true are taken as normal and false as no. The default can be changed using the status.showUntrackedFiles configuration variable documented in [git-config[1] ](/docs/git-config).     -v  --verbose
