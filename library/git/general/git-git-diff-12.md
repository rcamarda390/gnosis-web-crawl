---
title: "git git-diff: Generating patch text with -p"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-diff
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-diff: Generating patch text with -p."
relates_to:
  - by-subject/git/general/git-git-diff.md
  - by-subject/git/general/git-git-diff-11.md
  - by-subject/git/general/git-git-diff-13.md
---

# git git-diff

> Source: https://git-scm.com/docs/git-diff · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-diff: Generating patch text with -p.

## Generating patch text with -p

Running [git-diff[1] ](/docs/git-diff), [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), [git-diff-index[1] ](/docs/git-diff-index), [git-diff-tree[1] ](/docs/git-diff-tree), or [git-diff-files[1] ](/docs/git-diff-files) with the -p option produces patch text. You can customize the creation of patch text via the GIT_EXTERNAL_DIFF and the GIT_DIFF_OPTS environment variables (see [git[1] ](/docs/git)), and the diff attribute (see [gitattributes[5] ](/docs/gitattributes)).

What the -p option produces is slightly different from the traditional diff format:

1.

It is preceded by a "git diff" header that looks like this:

```
diff --git a/file1 b/file2
```

The a/ and b/ filenames are the same unless rename/copy is involved. Especially, even for a creation or a deletion, /dev/null is not used in place of the a/ or b/ filenames.

When a rename/copy is involved, file1 and file2 show the name of the source file of the rename/copy and the name of the file that the rename/copy produces, respectively.
1.

It is followed by one or more extended header lines:

```
old mode <mode>
new mode <mode>
deleted file mode <mode>
new file mode <mode>
copy from <path>
copy to <path>
rename from <path>
rename to <path>
similarity index <number>
dissimilarity index <number>
index <hash>..<hash> <mode>
```

File modes <mode> are printed as 6-digit octal numbers including the file type and file permission bits.

Path names in extended headers do not include the a/ and b/ prefixes.

The similarity index is the percentage of unchanged lines, and the dissimilarity index is the percentage of changed lines. It is a rounded down integer, followed by a percent sign. The similarity index value of 100% is thus reserved for two equal files, while 100% dissimilarity means that no line from the old file made it into the new one.

## Generating patch text with -p (cont. 1)

The index line includes the blob object names before and after the change. The <mode> is included if the file mode does not change; otherwise, separate lines indicate the old and the new mode.
1.

Pathnames with "unusual" characters are quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)).
1.

All the file1 files in the output refer to files before the commit, and all the file2 files refer to files after the commit. It is incorrect to apply each change to each file sequentially. For example, this patch will swap a and b:

```
diff --git a/a b/b
rename from a
rename to b
diff --git a/b b/a
rename from b
rename to a
```

1.

Hunk headers mention the name of the function to which the hunk applies. See "Defining a custom hunk-header" in [gitattributes[5] ](/docs/gitattributes) for details of how to tailor this to specific languages.
