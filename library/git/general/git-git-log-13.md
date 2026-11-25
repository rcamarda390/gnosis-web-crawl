---
title: "git git-log: Commit Formatting (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: Commit Formatting (cont. 4)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-12.md
  - by-subject/git/general/git-git-log-14.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: Commit Formatting (cont. 4).

## Commit Formatting (cont. 4)

```
	$ git rev-list --left-right --boundary --pretty=oneline A...B

	>bbbbbbb... 3rd on b
	>bbbbbbb... 2nd on b
	<aaaaaaa... 3rd on a
	<aaaaaaa... 2nd on a
	-yyyyyyy... 1st on b
	-xxxxxxx... 1st on a
```

    --graph

Draw a text-based graphical representation of the commit history on the left hand side of the output. This may cause extra lines to be printed in between commits, in order for the graph history to be drawn properly. Cannot be combined with --no-walk.

This enables parent rewriting, see History Simplification above.

This implies the --topo-order option by default, but the --date-order option may also be specified.   --show-linear-break[=<barrier>]

When --graph is not used, all history branches are flattened which can make it hard to see that the two consecutive commits do not belong to a linear branch. This option puts a barrier in between them in that case. If <barrier> is specified, it is the string that will be shown instead of the default one.  --graph-lane-limit=<n>

When --graph is used, limit the number of graph lanes to be shown. Lanes over the limit are replaced with a truncation mark ~. By default it is set to 0 (no limit), zero and negative values are ignored and treated as no limit.  --no-graph-indent  --graph-indent

When used with --graph, indent visual roots (commits with no parents or whose parents are not shown) to differentiate them from commits that are vertically adjacent but unrelated. Enabled by default. Use --no-graph-indent to disable or set log.graphIndent to set a default preference.

## PRETTY FORMATS

If the commit is a merge, and if the pretty-format is not oneline, email or raw, an additional line is inserted before the Author: line. This line begins with "Merge: " and the hashes of ancestral commits are printed, separated by spaces. Note that the listed commits may not necessarily be the list of the direct parent commits if you have limited your view of history: for example, if you are only interested in changes related to a certain directory or file.

There are several built-in formats, and you can define additional formats by setting a pretty.<name> config option to either another format name, or a format: string, as described below (see [git-config[1] ](/docs/git-config)). Here are the details of the built-in formats:

  oneline

```
<hash> <title-line>
```

This is designed to be as compact as possible.   short

```
commit <hash>
Author: <author>
_
    <title-line>_
```

   medium

```
commit <hash>
Author: <author>
Date:   <author-date>
_
    <title-line>

    <full-commit-message>_
```

   full

```
commit <hash>
Author: <author>
Commit: <committer>
_
    <title-line>

    <full-commit-message>_
```

   fuller

```
commit <hash>
Author:     <author>
AuthorDate: <author-date>
Commit:     <committer>
CommitDate: <committer-date>
_
     <title-line>

     <full-commit-message>_
```

   reference

```
<abbrev-hash> (<title-line>, <short-author-date>)
```

This format is used to refer to another commit in a commit message and is the same as --pretty='format:%C(auto)%h (%s, %ad). By default, the date is formatted with --date=short unless another --date option is explicitly specified. As with any format: with format placeholders, its output is not affected by other options like --decorate and --walk-reflogs.   email

```
From <hash> <date>
From: <author>
Date: <author-date>
Subject: [PATCH] <title-line>
_
<full-commit-message>_
```

   mboxrd
