---
title: "git git-diff: Raw output format (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: Raw output format (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-10.md
  - by-subject/git/general/git-git-diff-12.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: Raw output format (cont. 1).

## Raw output format (cont. 1)

C: copy of a file into a new one
-

D: deletion of a file
-

M: modification of the contents or mode of a file
-

R: renaming of a file
-

T: change in the type of the file (regular file, symbolic link or submodule)
-

U: file is unmerged (you must complete the merge before it can be committed)
-

X: "unknown" change type (most probably a bug, please report it)

Status letters C and R are always followed by a score (denoting the percentage of similarity between the source and target of the move or copy). Status letter M may be followed by a score (denoting the percentage of dissimilarity) for file rewrites.

The sha1 for "dst" is shown as all 0’s if a file on the filesystem is out of sync with the index.

Example:

```
:100644 100644 5be4a4a 0000000 M file.c
```

Without the -z option, pathnames with "unusual" characters are quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)). Using -z the filename is output verbatim and the line is terminated by a NUL byte.

## diff format for merges

git-diff-tree, git-diff-files and git-diff --raw can take -c or --cc option to generate diff output also for merge commits. The output differs from the format described above in the following way:

1.

there is a colon for each parent
1.

there are more "src" modes and "src" sha1
1.

status is concatenated status characters for each parent
1.

no optional "score" number
1.

tab-separated pathname(s) of the file

For -c and --cc, only the destination or final path is shown even if the file was renamed on any side of history. With --combined-all-paths, the name of the path in each parent is shown followed by the name of the path in the merge commit.

Examples for -c and --cc without --combined-all-paths:

```
::100644 100644 100644 fabadb8 cc95eb0 4866510 MM	desc.c
::100755 100755 100755 52b7a2d 6d1ac04 d2ac7d7 RM	bar.sh
::100644 100644 100644 e07d6c5 9042e82 ee91881 RR	phooey.c
```

Examples when --combined-all-paths added to either -c or --cc:

```
::100644 100644 100644 fabadb8 cc95eb0 4866510 MM	desc.c	desc.c	desc.c
::100755 100755 100755 52b7a2d 6d1ac04 d2ac7d7 RM	foo.sh	bar.sh	bar.sh
::100644 100644 100644 e07d6c5 9042e82 ee91881 RR	fooey.c	fuey.c	phooey.c
```

Note that combined diff lists only files which were modified from all parents.
