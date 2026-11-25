---
title: "git git-log: DIFF FORMATTING (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: DIFF FORMATTING (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-18.md
  - by-subject/git/general/git-git-log-20.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: DIFF FORMATTING (cont. 2).

## DIFF FORMATTING (cont. 2)

For each commit, show a summary of changes using the raw diff format. See the "RAW OUTPUT FORMAT" section of [git-diff[1] ](/docs/git-diff). This is different from showing the log itself in raw format, which you can achieve with --format=raw.  --patch-with-raw

Synonym for -p --raw.  -t

Show the tree objects in the diff output.  --indent-heuristic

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

Spend extra time to make sure the smallest possible diff is produced.  patience

Use "patience diff" algorithm when generating patches.  histogram

This algorithm extends the patience algorithm to "support low-occurrence common elements".

For instance, if you configured the diff.algorithm variable to a non-default value and want to use the default one, then you have to use --diff-algorithm=default option.   --stat[=<width>[,<name-width>[,<count>] ] ]

## DIFF FORMATTING (cont. 3)

Generate a diffstat. By default, as much space as necessary will be used for the filename part, and the rest for the graph part. Maximum width defaults to terminal width, or 80 columns if not connected to a terminal, and can be overridden by <width>. The width of the filename part can be limited by giving another width <name-width> after a comma or by setting diff.statNameWidth=<name-width>. The width of the graph part can be limited by using --stat-graph-width=<graph-width> or by setting diff.statGraphWidth=<graph-width>. Using --stat or --stat-graph-width affects all commands generating a stat graph, while setting diff.statNameWidth or diff.statGraphWidth does not affect git format-patch. By giving a third parameter <count>, you can limit the output to the first <count> lines, followed by ... if there are more.

These parameters can also be set individually with --stat-width=<width>, --stat-name-width=<name-width> and --stat-count=<count>.   --compact-summary

Output a condensed summary of extended header information such as file creations or deletions ("new" or "gone", optionally +l if it’s a symlink) and mode changes (+x or -x for adding or removing executable bit respectively) in diffstat. The information is put between the filename part and the graph part. Implies --stat.  --numstat

Similar to --stat, but shows number of added and deleted lines in decimal notation and pathname without abbreviation, to make it more machine friendly. For binary files, outputs two - instead of saying 0 0.  --shortstat

Output only the last line of the --stat format containing total number of modified files, as well as number of added and deleted lines.  -X [<param>,...]  --dirstat[=<param>,...]
