---
title: "git gitignore: EXAMPLES"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitignore
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitignore: EXAMPLES."
relates_to:
  - by-subject/git/general/git-gitignore.md
  - by-subject/git/general/git-gitignore-2.md
---

# git gitignore

> Source: https://git-scm.com/docs/gitignore · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitignore: EXAMPLES.

## EXAMPLES

-

The pattern hello.* matches any file or directory whose name begins with hello.. If one wants to restrict this only to the directory and not in its subdirectories, one can prepend the pattern with a slash, i.e. /hello.*; the pattern now matches hello.txt, hello.c but not a/hello.java.
-

The pattern foo/ will match a directory foo and paths underneath it, but will not match a regular file or a symbolic link foo (this is consistent with the way how pathspec works in general in Git)
-

The pattern doc/frotz and /doc/frotz have the same effect in any .gitignore file. In other words, a leading slash is not relevant if there is already a middle slash in the pattern.
-

The pattern foo/*, matches foo/test.json (a regular file), foo/bar (a directory), but it does not match foo/bar/hello.c (a regular file), as the asterisk in the pattern does not match bar/hello.c which has a slash in it.

```
    $ git status
    [...]
    # Untracked files:
    [...]
    #       Documentation/foo.html
    #       Documentation/gitignore.html
    #       file.o
    #       lib.a
    #       src/internal.o
    [...]
    $ cat .git/info/exclude
    # ignore objects and archives, anywhere in the tree.
    *.[oa]
    $ cat Documentation/.gitignore
    # ignore generated html files,
    *.html
    # except foo.html which is maintained by hand
    !foo.html
    $ git status
    [...]
    # Untracked files:
    [...]
    #       Documentation/foo.html
    [...]
```

Another example:

```
    $ cat .gitignore
    vmlinux*
    $ ls arch/foo/kernel/vm*
    arch/foo/kernel/vmlinux.lds.S
    $ echo '!/vmlinux*' >arch/foo/kernel/.gitignore
```

The second .gitignore prevents Git from ignoring arch/foo/kernel/vmlinux.lds.S.

Example to exclude everything except a specific directory foo/bar (note the /* - without the slash, the wildcard would also exclude everything within foo/bar):

## EXAMPLES (cont. 1)

```
    $ cat .gitignore
    # exclude everything except directory foo/bar
    /*
    !/foo
    /foo/*
    !/foo/bar
```

## SEE ALSO

[git-rm[1] ](/docs/git-rm), [gitrepository-layout[5] ](/docs/gitrepository-layout), [git-check-ignore[1] ](/docs/git-check-ignore)

## GIT

Part of the [git[1] ](/docs/git) suite

### gitignore
