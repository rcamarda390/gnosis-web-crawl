---
title: "git git-diff: Combined diff format (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: Combined diff format (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-13.md
  - by-subject/git/general/git-git-diff-15.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: Combined diff format (cont. 2).

## Combined diff format (cont. 2)

When shown by git diff-tree -c, it compares the parents of a merge commit with the merge result (i.e. file1..fileN are the parents). When shown by git diff-files -c, it compares the two unresolved merge parents with the working tree file (i.e. file1 is stage 2 aka "our version", file2 is stage 3 aka "their version").

## other diff formats

The --summary option describes newly added, deleted, renamed and copied files. The --stat option adds diffstat(1) graph to the output. These options can be combined with other options, such as -p, and are meant for human consumption.

When showing a change that involves a rename or a copy, --stat output formats the pathnames compactly by combining common prefix and suffix of the pathnames. For example, a change that moves arch/i386/Makefile to arch/x86/Makefile while modifying 4 lines will be shown like this:

```
arch/{i386 => x86}/Makefile    |   4 +--
```

The --numstat option gives the diffstat(1) information but is designed for easier machine consumption. An entry in --numstat output looks like this:

```
1	2	README
3	1	arch/{i386 => x86}/Makefile
```

That is, from left to right:

1.

the number of added lines;
1.

a tab;
1.

the number of deleted lines;
1.

a tab;
1.

pathname (possibly with rename/copy information);
1.

a newline.

When -z output option is in effect, the output is formatted this way:

```
1	2	README NUL
3	1	NUL arch/i386/Makefile NUL arch/x86/Makefile NUL
```

That is:

1.

the number of added lines;
1.

a tab;
1.

the number of deleted lines;
1.

a tab;
1.

a NUL (only exists if renamed/copied);
1.

pathname in preimage;
1.

a NUL (only exists if renamed/copied);
1.

pathname in postimage (only exists if renamed/copied);
1.

a NUL.

The extra NUL before the preimage path in renamed case is to allow scripts that read the output to tell if the current record being read is a single-path record or a rename/copy record without reading ahead. After reading added and deleted lines, reading up to NUL would yield the pathname, but if that is NUL, the record will show two paths.

## EXAMPLES

  Various ways to check your working tree

```
$ git diff            (1)
$ git diff --cached   (2)
$ git diff HEAD       (3)
$ git diff AUTO_MERGE (4)
```

1.

Changes in the working tree not yet staged for the next commit.
1.

Changes between the index and your last commit; what you would be committing if you run git commit without -a option.
1.

Changes in the working tree since your last commit; what you would be committing if you run git commit -a
1.

Changes in the working tree you’ve made to resolve textual conflicts so far.     Comparing with arbitrary commits

```
$ git diff test            (1)
$ git diff HEAD -- ./test  (2)
$ git diff HEAD^ HEAD      (3)
```

1.

Instead of using the tip of the current branch, compare with the tip of "test" branch.
1.

Instead of comparing with the tip of "test" branch, compare with the tip of the current branch, but limit the comparison to the file "test".
1.

Compare the version before the last commit and the last commit.     Comparing branches

```
$ git diff topic master    (1)
$ git diff topic..master   (2)
$ git diff topic...master  (3)
```

1.

Changes between the tips of the topic and the master branches.
1.

Same as above.
1.

Changes that occurred on the master branch since when the topic branch was started off it.     Limiting the diff output

```
$ git diff --diff-filter=MRC            (1)
$ git diff --name-status                (2)
$ git diff arch/i386 include/asm-i386   (3)
```

1.

Show only modification, rename, and copy, but not addition or deletion.
1.

Show only names and the nature of change, but not actual diff output.
1.

Limit diff output to named subtrees.     Munging the diff output

```
$ git diff --find-copies-harder -B -C  (1)
$ git diff -R                          (2)
```

1.

Spend extra cycles to find renames, copies and complete rewrites (very expensive).
1.

Output diff in reverse.
