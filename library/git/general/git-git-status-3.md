---
title: "git git-status: Short Format"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-status
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-status: Short Format."
relates_to:
  - by-subject/git/general/git-git-status.md
  - by-subject/git/general/git-git-status-2.md
  - by-subject/git/general/git-git-status-4.md
---

# git git-status

> Source: https://git-scm.com/docs/git-status · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-status: Short Format.

## Short Format

In the short-format, the status of each path is shown as one of these forms

```
<xy> <path>
<xy> <orig-path> -> <path>
```

where <orig-path> is where the renamed/copied contents came from. <orig-path> is only shown when the entry is renamed or copied. The <xy> is a two-letter status code XY.

The fields (including the ->) are separated from each other by a single space. If a filename contains whitespace or other nonprintable characters, that field will be quoted in the manner of a C string literal: surrounded by ASCII double quote (34) characters, and with interior special characters backslash-escaped.

There are three different types of states that are shown using this format, and each one uses the <xy> syntax differently:

-

When a merge is occurring and the merge was successful, or outside of a merge situation, X shows the status of the index and Y shows the status of the working tree.
-

When a merge conflict has occurred and has not yet been resolved, X and Y show the state introduced by each head of the merge, relative to the common ancestor. These paths are said to be unmerged.
-

When a path is untracked, X and Y are always the same, since they are unknown to the index. ?? is used for untracked paths. Ignored files are not listed unless --ignored is used; if it is, ignored files are indicated by !!.

Note that the term merge here also includes rebases using the default --merge strategy, cherry-picks, and anything else using the merge machinery.

In the following table, these three classes are shown in separate sections, and these characters are used for X and Y fields for the first two sections that show tracked paths:

  ' '

unmodified  M

modified  T

file type changed (regular file, symbolic link or submodule)  A

added  D

deleted  R

renamed  C

copied (if config option status.renames is set to "copies")  U

updated but unmerged

## Short Format (cont. 1)

|  X |  Y |  Meaning |
|   |   [AMD] |   not updated |
|   M |   [ MTD] |   updated in index |
|   T |   [ MTD] |   type changed in index |
|   A |   [ MTD] |   added to index |
|   D |   |   deleted from index |
|   R |   [ MTD] |   renamed in index |
|   C |   [ MTD] |   copied in index |
|   [MTARC] |   |   index and work tree matches |
|   [ MTARC] |   M |   work tree changed since index |
|   [ MTARC] |   T |   type changed in work tree since index |
|   [ MTARC] |   D |   deleted in work tree |
|   |   R |   renamed in work tree |
|   |   C |   copied in work tree |
|   D |   D |   unmerged, both deleted |
|   A |   U |   unmerged, added by us |
|   U |   D |   unmerged, deleted by them |
|   U |   A |   unmerged, added by them |
|   D |   U |   unmerged, deleted by us |
|   A |   A |   unmerged, both added |
|   U |   U |   unmerged, both modified |
|   ? |   ? |   untracked |
|   ! |   ! |   ignored |

Submodules have more state and instead report

  M

the submodule has a different HEAD than recorded in the index  m

the submodule has modified content  ?

the submodule has untracked files

This is since modified content or untracked files in a submodule cannot be added via git add in the superproject to prepare a commit.

m and ? are applied recursively. For example if a nested submodule in a submodule contains an untracked file, this is reported as ? as well.

If -b is used the short-format status is preceded by a line

```
{empty}## <branchname> <tracking-info>
```
