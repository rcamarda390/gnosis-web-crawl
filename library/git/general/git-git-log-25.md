---
title: "git git-log: DIFF FORMATTING (cont. 14)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: DIFF FORMATTING (cont. 14)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-24.md
  - by-subject/git/general/git-git-log-26.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: DIFF FORMATTING (cont. 14).

## DIFF FORMATTING (cont. 14)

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

## DIFF FORMATTING (cont. 15)

Show the context between diff hunks, up to the specified <number> of lines, thereby fusing hunks that are close to each other. Defaults to diff.interHunkContext or 0 if the config option is unset.  -W  --function-context

Show whole function as context lines for each change. The function names are determined in the same way as git diff works out patch hunk headers (see "Defining a custom hunk-header" in [gitattributes[5] ](/docs/gitattributes)).  --ext-diff

Allow an external diff helper to be executed. If you set an external diff driver with [gitattributes[5] ](/docs/gitattributes), you need to use this option with [git-log[1] ](/docs/git-log) and friends.  --no-ext-diff

Disallow external diff drivers.  --textconv  --no-textconv

Allow (or disallow) external text conversion filters to be run when comparing binary files. See [gitattributes[5] ](/docs/gitattributes) for details. Because textconv filters are typically a one-way conversion, the resulting diff is suitable for human consumption, but cannot be applied. For this reason, textconv filters are enabled by default only for [git-diff[1] ](/docs/git-diff) and [git-log[1] ](/docs/git-log), but not for [git-format-patch[1] ](/docs/git-format-patch) or diff plumbing commands.  --ignore-submodules[=(none|untracked|dirty|all)]
