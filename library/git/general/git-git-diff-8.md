---
title: "git git-diff: OPTIONS (cont. 11)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: OPTIONS (cont. 11)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-7.md
  - by-subject/git/general/git-git-diff-9.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: OPTIONS (cont. 11).

## OPTIONS (cont. 11)

See the pickaxe entry in [gitdiffcore[7] ](/docs/gitdiffcore) for more information.   --find-object=<object-id>

Look for differences that change the number of occurrences of the specified object. Similar to -S, just the argument is different in that it doesn’t search for a specific string but for a specific object id.

The object can be a blob or a submodule commit. It implies the -t option in git-log to also find trees.   --pickaxe-all

When -S or -G finds a change, show all the changes in that changeset, not just the files that contain the change in <string>.  --pickaxe-regex

Treat the <string> given to -S as an extended POSIX regular expression to match.  -O<orderfile>

Control the order in which files appear in the output. This overrides the diff.orderFile configuration variable (see [git-config[1] ](/docs/git-config)). To cancel diff.orderFile, use -O/dev/null.

The output order is determined by the order of glob patterns in <orderfile>. All files with pathnames that match the first pattern are output first, all files with pathnames that match the second pattern (but not the first) are output next, and so on. All files with pathnames that do not match any pattern are output last, as if there was an implicit match-all pattern at the end of the file. If multiple pathnames have the same rank (they match the same pattern but no earlier patterns), their output order relative to each other is the normal order.

<orderfile> is parsed as follows:

-

Blank lines are ignored, so they can be used as separators for readability.
-

Lines starting with a hash ("#") are ignored, so they can be used for comments. Add a backslash ("\") to the beginning of the pattern if it starts with a hash.
-

Each other line contains a single pattern.

## OPTIONS (cont. 12)

Patterns have the same syntax and semantics as patterns used for fnmatch(3) without the FNM_PATHNAME flag, except a pathname also matches a pattern if removing any number of the final pathname components matches the pattern. For example, the pattern "foo*bar" matches "fooasdfbar" and "foo/bar/baz/asdf" but not "foobarx".   --skip-to=<file>  --rotate-to=<file>

Discard the files before the named <file> from the output (i.e. skip to), or move them to the end of the output (i.e. rotate to). These options were invented primarily for the use of the git difftool command, and may not be very useful otherwise.  -R

Swap two inputs; that is, show differences from index or on-disk file to tree contents.  --relative[=<path>]  --no-relative

When run from a subdirectory of the project, it can be told to exclude changes outside the directory and show pathnames relative to it with this option. When you are not in a subdirectory (e.g. in a bare repository), you can name which subdirectory to make the output relative to by giving a <path> as an argument. --no-relative can be used to countermand both diff.relative config option and previous --relative.  -a  --text

Treat all files as text.  --ignore-cr-at-eol

Ignore carriage-return at the end of line when doing a comparison.  --ignore-space-at-eol

Ignore changes in whitespace at EOL.  -b  --ignore-space-change

Ignore changes in amount of whitespace. This ignores whitespace at line end, and considers all other sequences of one or more whitespace characters to be equivalent.  -w  --ignore-all-space

Ignore whitespace when comparing lines. This ignores differences even if one line has whitespace where the other line has none.  --ignore-blank-lines

Ignore changes whose lines are all blank.  -I<regex>  --ignore-matching-lines=<regex>

Ignore changes whose all lines match <regex>. This option may be specified more than once.  --inter-hunk-context=<number>
