---
title: "git git-log: DIFF FORMATTING (cont. 12)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: DIFF FORMATTING (cont. 12)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-23.md
  - by-subject/git/general/git-git-log-25.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: DIFF FORMATTING (cont. 12).

## DIFF FORMATTING (cont. 12)

Select only files that are Added (A), Copied (C), Deleted (D), Modified (M), Renamed (R), have their type (i.e. regular file, symlink, submodule, …​) changed (T), are Unmerged (U), are Unknown (X), or have had their pairing Broken (B). Any combination of the filter characters (including none) can be used. When * (All-or-none) is added to the combination, all paths are selected if there is any file that matches other criteria in the comparison; if there is no file that matches other criteria, nothing is selected.

Also, these upper-case letters can be downcased to exclude. E.g. --diff-filter=ad excludes added and deleted paths.

Note that not all diffs can feature all types. For instance, copied and renamed entries cannot appear if detection for those types is disabled.   -S<string>

Look for differences that change the number of occurrences of the specified <string> (i.e. addition/deletion) in a file. Intended for the scripter’s use.

It is useful when you’re looking for an exact block of code (like a struct), and want to know the history of that block since it first came into being: use the feature iteratively to feed the interesting block in the preimage back into -S, and keep going until you get the very first version of the block.

Binary files are searched as well.   -G<regex>

Look for differences whose patch text contains added/removed lines that match <regex>.

To illustrate the difference between -S<regex> --pickaxe-regex and -G<regex>, consider a commit with the following diff in the same file:

```
+    return frotz(nitfol, two->ptr, 1, 0);
...
-    hit = frotz(nitfol, mf2.ptr, 1, 0);
```

While git log -G"frotz\(nitfol" will show this commit, git log  -S"frotz\(nitfol" --pickaxe-regex will not (because the number of occurrences of that string did not change).

Unless --text is supplied patches of binary files without a textconv filter will be ignored.

## DIFF FORMATTING (cont. 13)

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
