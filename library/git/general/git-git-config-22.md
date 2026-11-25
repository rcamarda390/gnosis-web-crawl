---
title: "git git-config: Variables (cont. 20)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 20)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-21.md
  - by-subject/git/general/git-git-config-23.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 20).

## Variables (cont. 20)

This variable determines the default value for variables such as color.diff and color.grep that control the use of color per command family. Its scope will expand as more commands learn configuration to set a default for the --color option. Set it to false or never if you prefer Git commands not to use color unless enabled explicitly with some other configuration or the --color option. Set it to always if you want all output not intended for machine consumption to use color, to true or auto (this is the default since Git 1.8.4) if you want such output to use color when written to the terminal.  column.ui

Specify whether supported commands should output in columns. This variable consists of a list of tokens separated by spaces or commas:

These options control when the feature should be enabled (defaults to never):

  always

always show in columns  never

never show in columns  auto

show in columns if the output is to the terminal

These options control layout (defaults to column). Setting any of these implies always if none of always, never, or auto are specified.

  column

fill columns before rows  row

fill rows before columns  plain

show in one column

Finally, these options can be combined with a layout option (defaults to nodense):

  dense

make unequal size columns to utilize more space  nodense

make equal size columns       column.branch

Specify whether to output branch listing in git branch in columns. See column.ui for details.  column.clean

Specify the layout when listing items in git clean -i, which always shows files and directories in columns. See column.ui for details.  column.status

Specify whether to output untracked files in git status in columns. See column.ui for details.  column.tag

Specify whether to output tag listings in git tag in columns. See column.ui for details.

  commit.cleanup

## Variables (cont. 21)

This setting overrides the default of the --cleanup option in git commit. See [git-commit[1] ](/docs/git-commit) for details. Changing the default can be useful when you always want to keep lines that begin with the comment character (core.commentChar, default #) in your log message, in which case you would do git config commit.cleanup whitespace (note that you will have to remove the help lines that begin with the comment character in the commit log template yourself, if you do this).  commit.gpgSign

A boolean to specify whether all commits should be GPG signed. Use of this option when doing operations such as rebase can result in a large number of commits being signed. It may be convenient to use an agent to avoid typing your GPG passphrase several times.  commit.status

A boolean to enable/disable inclusion of status information in the commit message template when using an editor to prepare the commit message. Defaults to true.  commit.template

Specify the pathname of a file to use as the template for new commit messages.  commit.verbose

A boolean or int to specify the level of verbosity with git commit. See [git-commit[1] ](/docs/git-commit) for details.  commitGraph.generationVersion

Specifies the type of generation number version to use when writing or reading the commit-graph file. If version 1 is specified, then the corrected commit dates will not be written or read. Defaults to 2.  commitGraph.maxNewFilters

Specifies the default value for the --max-new-filters option of git commit-graph write (c.f., [git-commit-graph[1] ](/docs/git-commit-graph)).  commitGraph.changedPaths
