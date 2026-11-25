---
title: "git git-status: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-status
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-status: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-status.md
  - by-subject/git/general/git-git-status-3.md
---

# git git-status

> Source: https://git-scm.com/docs/git-status · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-status: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

The default can be changed using the status.showUntrackedFiles configuration variable documented in [git-config[1] ](/docs/git-config).     --ignore-submodules[=<when>]

Ignore changes to submodules when looking for changes. <when> can be either none, untracked, dirty or all, which is the default.

  none

will consider the submodule modified when it either contains untracked or modified files or its HEAD differs from the commit recorded in the superproject and can be used to override any settings of the ignore option in [git-config[1] ](/docs/git-config) or [gitmodules[5] ](/docs/gitmodules).  untracked

submodules are not considered dirty when they only contain untracked content (but they are still scanned for modified content).  dirty

ignore all changes to the work tree of submodules, only changes to the commits stored in the superproject are shown (this was the behavior before 1.7.0).  all

hide all changes to submodules (and suppresses the output of submodule summaries when the config option status.submoduleSummary is set).     --ignored[=<mode>]

Show ignored files as well.

The mode parameter is used to specify the handling of ignored files. It is optional: it defaults to traditional.

The possible options are:

  traditional

Show ignored files and directories, unless --untracked-files=all is specified, in which case individual files in ignored directories are displayed.  no

Show no ignored files.  matching

Show ignored files and directories matching an ignore pattern.

Paths that explicitly match an ignored pattern are shown. If a directory matches an ignore pattern, then it is shown, but not paths contained in the ignored directory. If a directory does not match an ignore pattern, but all contents are ignored, then the directory is not shown, but all contents are shown.        -z

Terminate entries with NUL, instead of LF. This implies the --porcelain=v1 output format if no other format is given.  --column[=<options>]  --no-column

## OPTIONS (cont. 2)

Display untracked files in columns. See configuration variable column.status for option syntax. --column and --no-column without options are equivalent to always and never respectively.  --ahead-behind  --no-ahead-behind

Display or do not display detailed ahead/behind counts for the branch relative to its upstream branch. Defaults to true.  --renames  --no-renames

Turn on/off rename detection regardless of user configuration. See also [git-diff[1] ](/docs/git-diff) --no-renames.  --find-renames[=<n>]

Turn on rename detection, optionally setting the similarity threshold. See also [git-diff[1] ](/docs/git-diff) --find-renames.  <pathspec>...

See the pathspec entry in [gitglossary[7] ](/docs/gitglossary).

## OUTPUT

The output from this command is designed to be used as a commit template comment. The default, long format, is designed to be human readable, verbose and descriptive. Its contents and format are subject to change at any time.

The paths mentioned in the output, unlike many other Git commands, are made relative to the current directory if you are working in a subdirectory (this is on purpose, to help cutting and pasting). See the status.relativePaths config option below.
