---
title: "git git-status"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-status
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-status."
relates_to:
  - by-subject/git/general/git-git-status-2.md
---

# git git-status

> Source: https://git-scm.com/docs/git-status · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-status.

## NAME

git-status - Show the working tree status

## SYNOPSIS

```
git status [<options>] [--] [<pathspec>…​]
```

## DESCRIPTION

Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git (and are not ignored by [gitignore[5] ](/docs/gitignore)). The first are what you would commit by running git commit; the second and third are what you could commit by running git add before running git commit.

## OPTIONS

  -s  --short

Give the output in the short-format.  -b  --branch

Show the branch and tracking info even in short-format.  --show-stash

Show the number of entries currently stashed away.  --porcelain[=<version>]

Give the output in an easy-to-parse format for scripts. This is similar to the short output, but will remain stable across Git versions and regardless of user configuration. See below for details.

The <version> parameter is used to specify the format version. This is optional and defaults to the original version v1 format.   --long

Give the output in the long-format. This is the default.  -v  --verbose

In addition to the names of files that have been changed, also show the textual changes that are staged to be committed (i.e., like the output of git diff --cached). If -v is specified twice, then also show the changes in the working tree that have not yet been staged (i.e., like the output of git diff).  -u[<mode>]  --untracked-files[=<mode>]

Show untracked files.

The mode parameter is used to specify the handling of untracked files. It is optional: it defaults to all, and if specified, it must be stuck to the option (e.g. -uno, but not -u no).

The possible options are:

  no

Show no untracked files.  normal

Show untracked files and directories.  all

Also show individual files in untracked directories.

When -u option is not used, untracked files and directories are shown (i.e. the same as specifying normal), to help you avoid forgetting to add newly created files. Because it takes extra work to find untracked files in the filesystem, this mode may take some time in a large working tree. Consider enabling untracked cache and split index if supported (see git update-index --untracked-cache and git update-index --split-index), Otherwise you can use no to have git status return more quickly without showing untracked files. All usual spellings for Boolean value true are taken as normal and false as no.
