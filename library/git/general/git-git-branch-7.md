---
title: "git git-branch: EXAMPLES"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-branch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-branch: EXAMPLES."
relates_to:
  - by-subject/git/general/git-git-branch.md
  - by-subject/git/general/git-git-branch-6.md
---

# git git-branch

> Source: https://git-scm.com/docs/git-branch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-branch: EXAMPLES.

## EXAMPLES

  Start development from a known tag

```
$ git clone git://git.kernel.org/pub/scm/.../linux-2.6 my2.6
$ cd my2.6
$ git branch my2.6.14 v2.6.14   (1)
$ git switch my2.6.14
```

1.

This step and the next one could be combined into a single step with "checkout -b my2.6.14 v2.6.14".     Delete an unneeded branch

```
$ git clone git://git.kernel.org/.../git.git my.git
$ cd my.git
$ git branch -d -r origin/todo origin/html origin/man   (1)
$ git branch -D test                                    (2)
```

1.

Delete the remote-tracking branches "todo", "html" and "man". The next git fetch or git pull will create them again unless you configure them not to. See [git-fetch[1] ](/docs/git-fetch).
1.

Delete the "test" branch even if the "master" branch (or whichever branch is currently checked out) does not have all commits from the test branch.     Listing branches from a specific remote

```
$ git branch -r -l '<remote>/<pattern>'                 (1)
$ git for-each-ref 'refs/remotes/<remote>/<pattern>'    (2)
```

1.

Using -a would conflate <remote> with any local branches you happen to have been prefixed with the same <remote> pattern.
1.

for-each-ref can take a wide range of options. See [git-for-each-ref[1] ](/docs/git-for-each-ref)

Patterns will normally need quoting.

## NOTES

If you are creating a branch that you want to switch to immediately, it is easier to use the git switch command with its -c option to do the same thing with a single command.

The options --contains, --no-contains, --merged and --no-merged serve four related but different purposes:

-

--contains <commit> is used to find all branches which will need special attention if <commit> were to be rebased or amended, since those branches contain the specified <commit>.
-

--no-contains <commit> is the inverse of that, i.e. branches that don’t contain the specified <commit>.
-

--merged is used to find all branches which can be safely deleted, since those branches are fully contained by HEAD.
-

--no-merged is used to find branches which are candidates for merging into HEAD, since those branches are not fully contained by HEAD.

When combining multiple --contains and --no-contains filters, only references that contain at least one of the --contains commits and contain none of the --no-contains commits are shown.

When combining multiple --merged and --no-merged filters, only references that are reachable from at least one of the --merged commits and from none of the --no-merged commits are shown.

## SEE ALSO

[git-check-ref-format[1] ](/docs/git-check-ref-format), [git-fetch[1] ](/docs/git-fetch), [git-remote[1] ](/docs/git-remote), ["Understanding history: What is a branch?"](https://git-scm.com/docs/user-manual#what-is-a-branch) in the Git User’s Manual.

## GIT

Part of the [git[1] ](/docs/git) suite

### branch
