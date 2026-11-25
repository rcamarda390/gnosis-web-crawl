---
title: "git git-config: Variables (cont. 16)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 16)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-19.md
  - by-subject/git/general/git-git-config-21.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 16).

## Variables (cont. 16)

This setting should be set to a comma-separated list of color and date settings, starting and ending with a color, the dates should be set from oldest to newest. The metadata will be colored with the specified colors if the line was introduced before the given timestamp, overwriting older timestamped colors.

Instead of an absolute timestamp relative timestamps work as well, e.g. 2.weeks.ago is valid to address anything older than 2 weeks.

It defaults to blue,12 month ago,white,1 month ago,red, which colors everything older than one year blue, recent changes between one month and one year old are kept white, and lines introduced within the last month are colored red.   color.blame.repeatedLines

Use the specified color to colorize line annotations for git blame --color-lines, if they come from the same commit as the preceding line. Defaults to cyan.  color.branch

A boolean to enable/disable color in the output of [git-branch[1] ](/docs/git-branch). May be set to always, false (or never) or auto (or true), in which case colors are used only when the output is to a terminal. If unset, then the value of color.ui is used (auto by default).  color.branch.<slot>

Use customized color for branch coloration. <slot> is one of current (the current branch), local (a local branch), remote (a remote-tracking branch in refs/remotes/), upstream (upstream tracking branch), plain (other refs).  color.diff

Whether to use ANSI escape sequences to add color to patches. If this is set to always, [git-diff[1] ](/docs/git-diff), [git-log[1] ](/docs/git-log), and [git-show[1] ](/docs/git-show) will use color for all patches. If it is set to true or auto, those commands will only use color when output is to the terminal. If unset, then the value of color.ui is used (auto by default).

This does not affect [git-format-patch[1] ](/docs/git-format-patch) or the git-diff-* plumbing commands. Can be overridden on the command line with the --color[=<when>] option.   color.diff.<slot>

## Variables (cont. 17)

Use customized color for diff colorization. <slot> specifies which part of the patch to use the specified color, and is one of context (context text - plain is a historical synonym), meta (metainformation), frag (hunk header), func (function in hunk header), old (removed lines), new (added lines), commit (commit headers), whitespace (highlighting whitespace errors), oldMoved (deleted lines), newMoved (added lines), oldMovedDimmed, oldMovedAlternative, oldMovedAlternativeDimmed, newMovedDimmed, newMovedAlternative newMovedAlternativeDimmed (See the <mode> setting of --color-moved in [git-diff[1] ](/docs/git-diff) for details), contextDimmed, oldDimmed, newDimmed, contextBold, oldBold, and newBold (see [git-range-diff[1] ](/docs/git-range-diff) for details).  color.decorate.<slot>

Use customized color for git log --decorate output. <slot> is one of branch, remoteBranch, tag, stash or HEAD for local branches, remote-tracking branches, tags, stash and HEAD, respectively and grafted for grafted commits.  color.grep

When set to always, always highlight matches. When false (or never), never. When set to true or auto, use color only when the output is written to the terminal. If unset, then the value of color.ui is used (auto by default).  color.grep.<slot>

Use customized color for grep colorization. <slot> specifies which part of the line to use the specified color, and is one of

  context

non-matching text in context lines (when using -A, -B, or -C)  filename

filename prefix (when not using -h)  function

function name lines (when using -p)  lineNumber

line number prefix (when using -n)  column

column number prefix (when using --column)  match

matching text (same as setting matchContext and matchSelected)  matchContext

matching text in context lines  matchSelected

matching text in selected lines. Also, used to customize the following [git-log[1] ](/docs/git-log) subcommands: --grep, --author, and --committer.  selected
