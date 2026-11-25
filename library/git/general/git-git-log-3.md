---
title: "git git-log: Commit Limiting"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: Commit Limiting."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-2.md
  - by-subject/git/general/git-git-log-4.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: Commit Limiting.

## Commit Limiting

Besides specifying a range of commits that should be listed using the special notations explained in the description, additional commit limiting may be applied.

Using more options generally further limits the output (e.g. --since=<date1> limits to commits newer than <date1>, and using it with --grep=<pattern> further limits to commits whose log message has a line that matches <pattern>), unless otherwise noted.

Note that these are applied before commit ordering and formatting options, such as --reverse.

  -<number>  -n <number>  --max-count=<number>

Limit the output to the first <number> commits that would be shown.  --max-count-oldest=<number>

Limit the output to the last <number> commits that would be shown.  --skip=<number>

Skip <number> commits before starting to show the commit output.  --since=<date>  --after=<date>

Show commits more recent than <date>. As a special case, today means the last midnight.  --since-as-filter=<date>

Show all commits more recent than <date>. This visits all commits in the range, rather than stopping at the first commit which is older than <date>.  --until=<date>  --before=<date>

Show commits older than <date>.  --author=<pattern>  --committer=<pattern>

Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen (similarly for multiple --committer=<pattern>).  --grep-reflog=<pattern>

Limit the commits output to ones with reflog entries that match the <pattern> regular expression. With more than one --grep-reflog, commits whose reflog message matches any of the given patterns are chosen. It is an error to use this option unless --walk-reflogs is in use.  --grep=<pattern>

## Commit Limiting (cont. 1)

Limit the commits output to ones with a log message that matches the <pattern> regular expression. With more than one --grep=<pattern>, commits whose message matches any of the <pattern> are chosen (but see --all-match).

When --notes is in effect, the message from the notes is matched as if it were part of the log message.   --all-match

Limit the commits output to ones that match all given --grep, instead of ones that match at least one.  --invert-grep

Limit the commits output to ones with a log message that do not match the <pattern> specified with --grep=<pattern>.  -i  --regexp-ignore-case

Match the regular expression limiting patterns without regard to letter case.  --basic-regexp

Consider the limiting patterns to be basic regular expressions; this is the default.  -E  --extended-regexp

Consider the limiting patterns to be extended regular expressions instead of the default basic regular expressions.  -F  --fixed-strings

Consider the limiting patterns to be fixed strings (don’t interpret pattern as a regular expression).  -P  --perl-regexp

Consider the limiting patterns to be Perl-compatible regular expressions.

Support for these types of regular expressions is an optional compile-time dependency. If Git wasn’t compiled with support for them providing this option will cause it to die.   --remove-empty

Stop when a given path disappears from the tree.  --merges

Print only merge commits. This is exactly the same as --min-parents=2.  --no-merges

Do not print commits with more than one parent. This is exactly the same as --max-parents=1.  --min-parents=<number>  --max-parents=<number>  --no-min-parents  --no-max-parents

Show only commits which have at least (or at most) that many parent commits. In particular, --max-parents=1 is the same as --no-merges, --min-parents=2 is the same as --merges. --max-parents=0 gives all root commits and --min-parents=3 all octopus merges.
