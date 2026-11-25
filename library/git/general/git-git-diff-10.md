---
title: "git git-diff: OPTIONS (cont. 15)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: OPTIONS (cont. 15)."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-9.md
  - by-subject/git/general/git-git-diff-11.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: OPTIONS (cont. 15).

## OPTIONS (cont. 15)

--max-depth=1 -- foo: foo/bar
-

--max-depth=1 -- foo/bar: foo/bar/baz
-

--max-depth=1 -- foo foo/bar: foo/bar/baz
-

--max-depth=2 -- foo: foo/bar/baz

If no pathspec is given, the depth is measured as if all top-level entries were specified. Note that this is different than measuring from the root, in that --max-depth=0 would still return foo. This allows you to still limit depth while asking for a subset of the top-level entries.

Note that this option is only supported for diffs between tree objects, not against the index or working tree.

For more detailed explanation on these common options, see also [gitdiffcore[7] ](/docs/gitdiffcore).

  -1  --base  -2  --ours  -3  --theirs

Compare the working tree with

-

the "base" version (stage #1) when using -1 or --base,
-

"our branch" (stage #2) when using -2 or --ours, or
-

"their branch" (stage #3) when using -3 or --theirs.

The index contains these stages only for unmerged entries i.e. while resolving conflicts. See [git-read-tree[1] ](/docs/git-read-tree) section "3-Way Merge" for detailed information.   -0

Omit diff output for unmerged entries and just show "Unmerged". Can be used only when comparing the working tree with the index.  <path>...

The <path> parameters, when given, are used to limit the diff to the named paths (you can give directory names and get diff for all files under them).

## Raw output format

The raw output format from git-diff-index, git-diff-tree, git-diff-files and git diff --raw are very similar.

These commands all compare two sets of things; what is compared differs:

  git-diff-index <tree-ish>

compares the <tree-ish> and the files on the filesystem.  git-diff-index --cached <tree-ish>

compares the <tree-ish> and the index.  git-diff-tree [-r] <tree-ish-1> <tree-ish-2> [<pattern>...]

compares the trees named by the two arguments.  git-diff-files [<pattern>...]

compares the index and the files on the filesystem.

All the commands print one output line per changed file, except git diff-files in the case of an unmerged file, which prints both an "unmerged" and an "in-place edit" line.

An output line is formatted this way:

```
in-place edit  :100644 100644 bcd1234 0123456 M file0
copy-edit      :100644 100644 abcd123 1234567 C68 file1 file2
rename-edit    :100644 100644 abcd123 1234567 R86 file1 file3
create         :000000 100644 0000000 1234567 A file4
delete         :100644 000000 1234567 0000000 D file5
unmerged       :000000 000000 0000000 0000000 U file6
```

That is, from the left to the right:

1.

a colon.
1.

mode for "src"; 000000 if creation, or if "src" is from the index and is unmerged.
1.

a space.
1.

mode for "dst"; 000000 if deletion, or if "dst" is from the index and is unmerged.
1.

a space.
1.

sha1 for "src"; 0{40} if creation, or if "src" is from the index and is unmerged.
1.

a space.
1.

sha1 for "dst"; 0{40} if deletion, if "dst" is from the index and is unmerged, or if "dst" is from the work tree and is out of sync with the index.
1.

a space.
1.

status, followed by optional "score" number.
1.

a tab or a NUL when -z option is used.
1.

path for "src"
1.

a tab or a NUL when -z option is used; only exists for C or R.
1.

path for "dst"; only exists for C or R.
1.

an LF or a NUL when -z option is used, to terminate the record.

Possible status letters are:

-

A: addition of a file
-
