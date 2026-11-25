---
title: "git git-blame: THE PORCELAIN FORMAT"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-blame
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-blame: THE PORCELAIN FORMAT."
relates_to:
  - by-subject/git/general/git-git-blame.md
  - by-subject/git/general/git-git-blame-3.md
  - by-subject/git/general/git-git-blame-5.md
---

# git git-blame

> Source: https://git-scm.com/docs/git-blame · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-blame: THE PORCELAIN FORMAT.

## THE PORCELAIN FORMAT

In this format, each line is output after a header; the header at the minimum has the first line which has:

-

40-byte SHA-1 of the commit the line is attributed to;
-

the line number of the line in the original file;
-

the line number of the line in the final file;
-

on a line that starts a group of lines from a different commit than the previous one, the number of lines in this group. On subsequent lines this field is absent.

This header line is followed by the following information at least once for each commit:

-

the author name (author), email (author-mail), time (author-time), and time zone (author-tz); similarly for committer.
-

the filename in the commit that the line is attributed to.
-

the first line of the commit log message (summary).

The contents of the actual line are output after the above header, prefixed by a TAB. This is to allow adding more header elements later.

The porcelain format generally suppresses commit information that has already been seen. For example, two lines that are blamed to the same commit will both be shown, but the details for that commit will be shown only once. Information which is specific to individual lines will not be grouped together, like revs to be marked ignored or unblamable. This is more efficient, but may require more state be kept by the reader. The --line-porcelain option can be used to output full commit information for each line, allowing simpler (but less efficient) usage like:

```
# count the number of lines attributed to each author
git blame --line-porcelain file |
sed -n 's/^author //p' |
sort | uniq -c | sort -rn
```

## SPECIFYING RANGES

Unlike git blame and git annotate in older versions of git, the extent of the annotation can be limited to both line ranges and revision ranges. The -L option, which limits annotation to a range of lines, may be specified multiple times.

When you are interested in finding the origin for lines 40-60 for file foo, you can use the -L option like so (they mean the same thing — both ask for 21 lines starting at line 40):

```
git blame -L 40,60 foo
git blame -L 40,+21 foo
```

Also you can use a regular expression to specify the line range:

```
git blame -L '/^sub hello {/,/^}$/' foo
```

which limits the annotation to the body of the hello subroutine.

When you are not interested in changes older than version v2.6.18, or changes older than 3 weeks, you can use revision range specifiers similar to git rev-list:

```
git blame v2.6.18.. -- foo
git blame --since=3.weeks -- foo
```

When revision range specifiers are used to limit the annotation, lines that have not changed since the range boundary (either the commit v2.6.18 or the most recent commit that is more than 3 weeks old in the above example) are blamed for that range boundary commit.

A particularly useful way is to see if an added file has lines created by copy-and-paste from existing files. Sometimes this indicates that the developer was being sloppy and did not refactor the code properly. You can first find the commit that introduced the file with:

```
git log --diff-filter=A --pretty=short -- foo
```

and then annotate the change between the commit and its parents, using commit^! notation:

```
git blame -C -C -f $commit^! -- foo
```
