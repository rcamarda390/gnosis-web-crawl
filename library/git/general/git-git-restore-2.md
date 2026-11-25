---
title: "git git-restore: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-restore
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-restore: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-restore.md
  - by-subject/git/general/git-git-restore-3.md
---

# git git-restore

> Source: https://git-scm.com/docs/git-restore · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-restore: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

Note that during git rebase and git pull --rebase, ours and theirs may appear swapped. See the explanation of the same options in [git-checkout[1] ](/docs/git-checkout) for details.   -m  --merge

When restoring files on the working tree from the index, recreate the conflicted merge in the unmerged paths. This option cannot be used when checking out paths from a tree-ish (i.e. with the --source option).  --conflict=<style>

The same as --merge option above, but changes the way the conflicting hunks are presented, overriding the merge.conflictStyle configuration variable. Possible values are merge (default), diff3, and zdiff3.  --ignore-unmerged

When restoring files on the working tree from the index, do not abort the operation if there are unmerged entries and neither --ours, --theirs, --merge or --conflict is specified. Unmerged paths on the working tree are left alone.  --ignore-skip-worktree-bits

In sparse checkout mode, the default is to only update entries matched by <pathspec> and sparse patterns in $GIT_DIR/info/sparse-checkout. This option ignores the sparse patterns and unconditionally restores any files in <pathspec>.  --recurse-submodules  --no-recurse-submodules

If <pathspec> names an active submodule and the restore location includes the working tree, the submodule will only be updated if this option is given, in which case its working tree will be restored to the commit recorded in the superproject, and any local modifications overwritten. If nothing (or --no-recurse-submodules) is used, submodules working trees will not be updated. Just like [git-checkout[1] ](/docs/git-checkout), this will detach HEAD of the submodule.  --overlay  --no-overlay

In overlay mode, never remove files when restoring. In no-overlay mode, remove tracked files that do not appear in the <tree> of --source=<tree>, to make them match <tree> exactly. The default is no-overlay mode.  --pathspec-from-file=<file>

## OPTIONS (cont. 2)

Pathspec is passed in <file> instead of commandline args. If <file> is exactly - then standard input is used. Pathspec elements are separated by LF or CR/LF. Pathspec elements can be quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)). See also --pathspec-file-nul and global --literal-pathspecs.  --pathspec-file-nul

Only meaningful with --pathspec-from-file. Pathspec elements are separated with NUL character and all other characters are taken literally (including newlines and quotes).  --

Do not interpret any more arguments as options.  <pathspec>...

Limits the paths affected by the operation.

For more details, see the pathspec entry in [gitglossary[7] ](/docs/gitglossary).

## EXAMPLES

The following sequence switches to the master branch, reverts the Makefile to two revisions back, deletes hello.c by mistake, and gets it back from the index.

```
$ git switch master
$ git restore --source master~2 Makefile  (1)
$ rm -f hello.c
$ git restore hello.c                     (2)
```

1.

take a file out of another commit
1.

restore hello.c from the index

If you want to restore all C source files to match the version in the index, you can say

```
$ git restore '*.c'
```

Note the quotes around *.c. The file hello.c will also be restored, even though it is no longer in the working tree, because the file globbing is used to match entries in the index (not in the working tree by the shell).

To restore all files in the current directory

```
$ git restore .
```

or to restore all working tree files with top pathspec magic (see [gitglossary[7] ](/docs/gitglossary))

```
$ git restore :/
```

To restore a file in the index to match the version in HEAD (this is the same as using [git-reset[1] ](/docs/git-reset))

```
$ git restore --staged hello.c
```

or you can restore both the index and the working tree (this is the same as using [git-checkout[1] ](/docs/git-checkout))

```
$ git restore --source=HEAD --staged --worktree hello.c
```

or the short form which is more practical but less readable:

```
$ git restore -s@ -SW hello.c
```

## SEE ALSO

[git-checkout[1] ](/docs/git-checkout), [git-reset[1] ](/docs/git-reset)
