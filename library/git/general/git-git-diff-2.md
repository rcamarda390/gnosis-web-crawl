---
title: "git git-diff: DESCRIPTION (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: DESCRIPTION (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-3.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: DESCRIPTION (cont. 2).

## DESCRIPTION (cont. 2)

Just in case you are doing something exotic, it should be noted that all of the <commit> in the above description, except in the --merge-base case and in the last two forms that use .. notations, can be any <tree>. A tree of interest is the one pointed to by the ref named AUTO_MERGE, which is written by the ort merge strategy upon hitting merge conflicts (see [git-merge[1] ](/docs/git-merge)). Comparing the working tree with AUTO_MERGE shows changes you’ve made so far to resolve textual conflicts (see the examples below).

For a more complete list of ways to spell <commit>, see "SPECIFYING REVISIONS" section in [gitrevisions[7] ](/docs/gitrevisions). However, diff is about comparing two endpoints, not ranges, and the range notations (<commit>..<commit> and <commit>...<commit>) do not mean a range as defined in the "SPECIFYING RANGES" section in [gitrevisions[7] ](/docs/gitrevisions).

  git diff [<options>] <blob> <blob>

This form is to view the differences between the raw contents of two blob objects.

## OPTIONS

  -p  -u  --patch

Generate patch (see Generating patch text with -p). This is the default.  -s  --no-patch

Suppress all output from the diff machinery. Useful for commands like git show that show the patch by default to squelch their output, or to cancel the effect of options like --patch, --stat earlier on the command line in an alias.  -U<n>  --unified=<n>

Generate diffs with <n> lines of context. The number of context lines defaults to diff.context or 3 if the configuration variable is unset. (-U without <n> is silently accepted as a synonym for -p due to a historical accident). Implies --patch.  --output=<file>

Output to a specific file instead of stdout.  --output-indicator-new=<char>  --output-indicator-old=<char>  --output-indicator-context=<char>

Specify the character used to indicate new, old or context lines in the generated patch. Normally they are +, - and ' ' respectively.  --raw

Generate the diff in raw format.  --patch-with-raw

Synonym for -p --raw.  --indent-heuristic

Enable the heuristic that shifts diff hunk boundaries to make patches easier to read. This is the default.  --no-indent-heuristic

Disable the indent heuristic.  --minimal

Spend extra time to make sure the smallest possible diff is produced.  --patience

Generate a diff using the "patience diff" algorithm.  --histogram

Generate a diff using the "histogram diff" algorithm.  --anchored=<text>

Generate a diff using the "anchored diff" algorithm.

This option may be specified more than once.

If a line exists in both the source and destination, exists only once, and starts with <text>, this algorithm attempts to prevent it from appearing as a deletion or addition in the output. It uses the "patience diff" algorithm internally.   --diff-algorithm=(patience|minimal|histogram|myers)

Choose a diff algorithm. The variants are as follows:

  default  myers

The basic greedy diff algorithm. Currently, this is the default.  minimal
