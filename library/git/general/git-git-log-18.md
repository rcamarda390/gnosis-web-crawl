---
title: "git git-log: DIFF FORMATTING"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: DIFF FORMATTING."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-17.md
  - by-subject/git/general/git-git-log-19.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: DIFF FORMATTING.

## DIFF FORMATTING

By default, git log does not generate any diff output. The options below can be used to show the changes made by each commit.

Note that unless one of --diff-merges variants (including short -m, -c, --cc, and --dd options) is explicitly given, merge commits will not show a diff, even if a diff format like --patch is selected, nor will they match search options like -S. The exception is when --first-parent is in use, in which case first-parent is the default format for merge commits.

  -p  -u  --patch

Generate patch (see Generating patch text with -p).  -s  --no-patch

Suppress all output from the diff machinery. Useful for commands like git show that show the patch by default to squelch their output, or to cancel the effect of options like --patch, --stat earlier on the command line in an alias.  -m

Show diffs for merge commits in the default format. This is similar to --diff-merges=on, except -m will produce no output unless -p is given as well.  -c

Produce combined diff output for merge commits. Shortcut for --diff-merges=combined -p.  --cc

Produce dense combined diff output for merge commits. Shortcut for --diff-merges=dense-combined -p.  --dd

Produce diff with respect to first parent for both merge and regular commits. Shortcut for --diff-merges=first-parent -p.  --remerge-diff

Produce remerge-diff output for merge commits. Shortcut for --diff-merges=remerge -p.  --no-diff-merges

Synonym for --diff-merges=off.  --diff-merges=<format>

Specify diff format to be used for merge commits. Default is off unless --first-parent is in use, in which case first-parent is the default.

The following formats are supported:

  off  none

Disable output of diffs for merge commits. Useful to override implied value.  on  m

Make diff output for merge commits to be shown in the default format. The default format can be changed using log.diffMerges configuration variable, whose default value is separate.  first-parent  1

## DIFF FORMATTING (cont. 1)

Show full diff with respect to first parent. This is the same format as --patch produces for non-merge commits.  separate

Show full diff with respect to each of parents. Separate log entry and diff is generated for each parent.  combined  c

Show differences from each of the parents to the merge result simultaneously instead of showing pairwise diff between a parent and the result one at a time. Furthermore, it lists only files which were modified from all parents.  dense-combined  cc

Further compress output produced by --diff-merges=combined by omitting uninteresting hunks whose contents in the parents have only two variants and the merge result picks one of them without modification.  remerge  r

Remerge two-parent merge commits to create a temporary tree object—​potentially containing files with conflict markers and such. A diff is then shown between that temporary tree and the actual merge commit.

The output emitted when this option is used is subject to change, and so is its interaction with other options (unless explicitly documented).   --combined-all-paths

Cause combined diffs (used for merge commits) to list the name of the file from all parents. It thus only has effect when --diff-merges=[dense-]combined is in use, and is likely only useful if filename changes are detected (i.e. when either rename or copy detection have been requested).  -U<n>  --unified=<n>

Generate diffs with <n> lines of context. The number of context lines defaults to diff.context or 3 if the configuration variable is unset. (-U without <n> is silently accepted as a synonym for -p due to a historical accident). Implies --patch.  --output=<file>

Output to a specific file instead of stdout.  --output-indicator-new=<char>  --output-indicator-old=<char>  --output-indicator-context=<char>

Specify the character used to indicate new, old or context lines in the generated patch. Normally they are +, - and ' ' respectively.  --raw
