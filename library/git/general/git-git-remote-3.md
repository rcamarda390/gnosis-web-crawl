---
title: "git git-remote: EXIT STATUS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-remote
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-remote: EXIT STATUS."
relates_to:
  - by-subject/git/general/git-git-remote.md
  - by-subject/git/general/git-git-remote-2.md
---

# git git-remote

> Source: https://git-scm.com/docs/git-remote · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-remote: EXIT STATUS.

## EXIT STATUS

On success, the exit status is 0.

When subcommands such as add, rename, and remove can’t find the remote in question, the exit status is 2. When the remote already exists, the exit status is 3.

On any other error, the exit status may be any other non-zero value.

## EXAMPLES

-

Add a new remote, fetch, and check out a branch from it

```
$ git remote
origin
$ git branch -r
  origin/HEAD -> origin/master
  origin/master
$ git remote add staging git://git.kernel.org/.../gregkh/staging.git
$ git remote
origin
staging
$ git fetch staging
...
From git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging
 * [new branch]      master     -> staging/master
 * [new branch]      staging-linus -> staging/staging-linus
 * [new branch]      staging-next -> staging/staging-next
$ git branch -r
  origin/HEAD -> origin/master
  origin/master
  staging/master
  staging/staging-linus
  staging/staging-next
$ git switch -c staging staging/master
...
```

-

Imitate git clone but track only selected branches

```
$ mkdir project.git
$ cd project.git
$ git init
$ git remote add -f -t master -m master origin git://example.com/git.git/
$ git merge origin
```

## SEE ALSO

[git-fetch[1] ](/docs/git-fetch) [git-branch[1] ](/docs/git-branch) [git-config[1] ](/docs/git-config)

## GIT

Part of the [git[1] ](/docs/git) suite

### remote
