---
title: "git git-diff: CONFIGURATION (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: CONFIGURATION (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-15.md
  - by-subject/git/general/git-git-diff-17.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: CONFIGURATION (cont. 2).

## CONFIGURATION (cont. 2)

If this config variable is set, diff generation is not performed using the internal diff machinery, but using the given command. Can be overridden with the GIT_EXTERNAL_DIFF environment variable. The command is called with parameters as described under "git Diffs" in [git[1] ](/docs/git). Note: if you want to use an external diff program only on a subset of your files, you might want to use [gitattributes[5] ](/docs/gitattributes) instead.  diff.trustExitCode

If this boolean value is set to true then the diff.external command is expected to return exit code 0 if it considers the input files to be equal or 1 if it considers them to be different, like diff(1). If it is set to false, which is the default, then the command is expected to return exit code 0 regardless of equality. Any other exit code causes Git to report a fatal error.  diff.ignoreSubmodules

Sets the default value of --ignore-submodules. Note that this affects only git diff Porcelain, and not lower level diff commands such as git diff-files. git checkout and git switch also honor this setting when reporting uncommitted changes. Setting it to all disables the submodule summary normally shown by git commit and git status when status.submoduleSummary is set unless it is overridden by using the --ignore-submodules command-line option. The git submodule commands are not affected by this setting. By default this is set to untracked so that any untracked submodules are ignored.  diff.mnemonicPrefix

If set, git diff uses a prefix pair that is different from the standard a/ and b/ depending on what is being compared. When this configuration is in effect, reverse diff output also swaps the order of the prefixes:

  git diff

compares the (i)ndex and the (w)ork tree;  git diff HEAD

compares a (c)ommit and the (w)ork tree;  git diff --cached

compares a (c)ommit and the (i)ndex;  git diff HEAD:<file1> <file2>

compares an (o)bject and a (w)ork tree entity;  git diff --no-index <a> <b>

## CONFIGURATION (cont. 3)

compares two non-git things <a> and <b>.     diff.noPrefix

If set, git diff does not show any source or destination prefix.  diff.srcPrefix

If set, git diff uses this source prefix. Defaults to a/.  diff.dstPrefix

If set, git diff uses this destination prefix. Defaults to b/.  diff.relative

If set to true, git diff does not show changes outside of the directory and show pathnames relative to the current directory.  diff.orderFile

File indicating how to order files within a diff. See the -O option for details. If diff.orderFile is a relative pathname, it is treated as relative to the top of the working tree.  diff.renameLimit

The number of files to consider in the exhaustive portion of copy/rename detection; equivalent to the git diff option -l. If not set, the default value is currently 1000. This setting has no effect if rename detection is turned off.  diff.renames

Whether and how Git detects renames. If set to false, rename detection is disabled. If set to true, basic rename detection is enabled. If set to copies or copy, Git will detect copies, as well. Defaults to true. Note that this affects only git diff Porcelain like [git-diff[1] ](/docs/git-diff) and [git-log[1] ](/docs/git-log), and not lower level commands such as [git-diff-files[1] ](/docs/git-diff-files).  diff.suppressBlankEmpty

A boolean to inhibit the standard behavior of printing a space before each empty output line. Defaults to false.  diff.submodule

Specify the format in which differences in submodules are shown. The short format just shows the names of the commits at the beginning and end of the range. The log format lists the commits in the range like [git-submodule[1] ](/docs/git-submodule) summary does. The diff format shows an inline diff of the changed contents of the submodule. Defaults to short.  diff.wordRegex
