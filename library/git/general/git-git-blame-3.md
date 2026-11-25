---
title: "git git-blame: OPTIONS (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-blame
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-blame: OPTIONS (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-blame.md
  - by-subject/git/general/git-git-blame-2.md
  - by-subject/git/general/git-git-blame-4.md
---

# git git-blame

> Source: https://git-scm.com/docs/git-blame · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-blame: OPTIONS (cont. 3).

## OPTIONS (cont. 3)

Ignore changes made by the revision when assigning blame, as if the change never happened. Lines that were changed or added by an ignored commit will be blamed on the previous commit that changed that line or nearby lines. This option may be specified multiple times to ignore more than one revision. If the blame.markIgnoredLines config option is set, then lines that were changed by an ignored commit and attributed to another commit will be marked with a ? in the blame output. If the blame.markUnblamableLines config option is set, then those lines touched by an ignored commit that we could not attribute to another revision are marked with a *. In the porcelain modes, we print ignored and unblamable on a newline respectively.  --ignore-revs-file <file>

Ignore revisions listed in <file>, which must be in the same format as an fsck.skipList. This option may be repeated, and these files will be processed after any files specified with the blame.ignoreRevsFile config option. An empty file name, "", will clear the list of revs from previously processed files.  --color-lines

Color line annotations in the default format differently if they come from the same commit as the preceding line. This makes it easier to distinguish code blocks introduced by different commits. The color defaults to cyan and can be adjusted using the color.blame.repeatedLines config option.  --color-by-age

Color line annotations depending on the age of the line in the default format. The color.blame.highlightRecent config option controls what color is used for each range of age.  -h

Show help message.  -c

Use the same output mode as [git-annotate[1] ](/docs/git-annotate) (Default: off).  --score-debug

## OPTIONS (cont. 4)

Include debugging information related to the movement of lines between files (see -C) and lines moved within a file (see -M). The first number listed is the score. This is the number of alphanumeric characters detected as having been moved between or within files. This must be above a certain threshold for git blame to consider those lines of code to have been moved.  -f  --show-name

Show the filename in the original commit. By default the filename is shown if there is any line that came from a file with a different name, due to rename detection.  -n  --show-number

Show the line number in the original commit (Default: off).  -s

Suppress the author name and timestamp from the output.  -e  --show-email

Show the author email instead of the author name (Default: off). This can also be controlled via the blame.showEmail config option.  -w

Ignore whitespace when comparing the parent’s version and the child’s to find where the lines came from.  --diff-algorithm=(patience|minimal|histogram|myers)

Choose a diff algorithm. The variants are as follows:

  default  myers

The basic greedy diff algorithm. Currently, this is the default.  minimal

Spend extra time to make sure the smallest possible diff is produced.  patience

Use "patience diff" algorithm when generating patches.  histogram

This algorithm extends the patience algorithm to "support low-occurrence common elements".

For instance, if you configured the diff.algorithm variable to a non-default value and want to use the default one, then you have to use --diff-algorithm=default option.   --abbrev=<n>

Instead of using the default 7 hexadecimal digits as the abbreviated object name, use at least <n> digits, but ensure the commit object names are unique. If commits marked with caret (boundary), question mark (ignored) or asterisk (unblamable) are shown, extend unmarked object names to align them.

## THE DEFAULT FORMAT

When neither --porcelain nor --incremental option is specified, git blame will output annotation for each line with:

-

abbreviated object name for the commit the line came from;
-

author ident (by default the author name and date, unless -s or -e is specified); and
-

line number

before the line contents.
