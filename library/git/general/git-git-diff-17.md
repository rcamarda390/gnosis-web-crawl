---
title: "git git-diff: CONFIGURATION (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: CONFIGURATION (cont. 4)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-16.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: CONFIGURATION (cont. 4).

## CONFIGURATION (cont. 4)

A POSIX Extended Regular Expression used to determine what is a "word" when performing word-by-word difference calculations. Character sequences that match the regular expression are "words", all other characters are ignorable whitespace.  diff.<driver>.command

The custom diff driver command. See [gitattributes[5] ](/docs/gitattributes) for details.  diff.<driver>.trustExitCode

If this boolean value is set to true then the diff.<driver>.command command is expected to return exit code 0 if it considers the input files to be equal or 1 if it considers them to be different, like diff(1). If it is set to false, which is the default, then the command is expected to return exit code 0 regardless of equality. Any other exit code causes Git to report a fatal error.  diff.<driver>.xfuncname

The regular expression that the diff driver should use to recognize the hunk header. A built-in pattern may also be used. See [gitattributes[5] ](/docs/gitattributes) for details.  diff.<driver>.binary

Set this option to true to make the diff driver treat files as binary. See [gitattributes[5] ](/docs/gitattributes) for details.  diff.<driver>.textconv

The command that the diff driver should call to generate the text-converted version of a file. The result of the conversion is used to generate a human-readable diff. See [gitattributes[5] ](/docs/gitattributes) for details.  diff.<driver>.wordRegex

The regular expression that the diff driver should use to split words in a line. See [gitattributes[5] ](/docs/gitattributes) for details.  diff.<driver>.cachetextconv

Set this option to true to make the diff driver cache the text conversion outputs. See [gitattributes[5] ](/docs/gitattributes) for details.  diff.indentHeuristic

Set this option to false to disable the default heuristics that shift diff hunk boundaries to make patches easier to read.  diff.algorithm

Choose a diff algorithm. The variants are as follows:

  default  myers

## CONFIGURATION (cont. 5)

The basic greedy diff algorithm. Currently, this is the default.  minimal

Spend extra time to make sure the smallest possible diff is produced.  patience

Use "patience diff" algorithm when generating patches.  histogram

This algorithm extends the patience algorithm to "support low-occurrence common elements".       diff.wsErrorHighlight

Highlight whitespace errors in the context, old or new lines of the diff. Multiple values are separated by comma, none resets previous values, default reset the list to new and all is a shorthand for old,new,context. The whitespace errors are colored with color.diff.whitespace. The command line option --ws-error-highlight=<kind> overrides this setting.  diff.colorMoved

If set to either a valid <mode> or a true value, moved lines in a diff are colored differently. For details of valid modes see --color-moved. If simply set to true the default color mode will be used. When set to false, moved lines are not colored.  diff.colorMovedWS

When moved lines are colored using e.g. the diff.colorMoved setting, this option controls the mode how spaces are treated. For details of valid modes see --color-moved-ws in [git-diff[1] ](/docs/git-diff).

## SEE ALSO

diff(1), [git-difftool[1] ](/docs/git-difftool), [git-log[1] ](/docs/git-log), [gitdiffcore[7] ](/docs/gitdiffcore), [git-format-patch[1] ](/docs/git-format-patch), [git-apply[1] ](/docs/git-apply), [git-show[1] ](/docs/git-show)

## GIT

Part of the [git[1] ](/docs/git) suite

### diff
