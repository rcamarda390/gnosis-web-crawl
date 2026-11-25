---
title: "git git-pull"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-pull
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-pull."
relates_to:
  - by-subject/git/general/git-git-pull-2.md
---

# git git-pull

> Source: https://git-scm.com/docs/git-pull · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-pull.

## NAME

git-pull - Fetch from and integrate with another repository or a local branch

## SYNOPSIS

```
git pull [<options>] [<repository> [<refspec>…​]]
```

## DESCRIPTION

Integrate changes from a remote repository into the current branch.

First, git pull runs git fetch with the same arguments (excluding merge options) to fetch remote branch(es). Then it decides which remote branch to integrate: if you run git pull with no arguments this defaults to the upstream for the current branch. Then it integrates that branch into the current branch.

There are 4 main options for integrating the remote branch:

1.

git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. This is the default.
1.

git pull --rebase runs git rebase
1.

git pull --no-rebase runs git merge.
1.

git pull --squash runs git merge --squash

You can also set the configuration options pull.rebase, pull.squash, or pull.ff with your preferred behaviour.

If there’s a merge conflict during the merge or rebase that you don’t want to handle, you can safely abort it with git merge --abort or git rebase --abort.

## OPTIONS

  <repository>

The "remote" repository to pull from. This can be either a URL (see the section GIT URLS below) or the name of a remote (see the section REMOTES below).

Defaults to the configured upstream for the current branch, or origin. See UPSTREAM BRANCHES below for more on how to configure upstreams.   <refspec>

Which branch or other reference(s) to fetch and integrate into the current branch, for example main in git pull origin main. Defaults to the configured upstream for the current branch.

This can be a branch, tag, or other collection of reference(s). See <refspec> below under "Options related to fetching" for the full syntax, and DEFAULT BEHAVIOUR below for how git pull uses this argument to determine which remote branch to integrate.   -q  --quiet

This is passed to both underlying git-fetch to squelch reporting of during transfer, and underlying git-merge to squelch output during merging.  -v  --verbose

Pass --verbose to git-fetch and git-merge.  --recurse-submodules[=(yes|on-demand|no)]  --no-recurse-submodules

This option controls if new commits of populated submodules should be fetched, and if the working trees of active submodules should be updated, too (see [git-fetch[1] ](/docs/git-fetch), [git-config[1] ](/docs/git-config) and [gitmodules[5] ](/docs/gitmodules)).

If the checkout is done via rebase, local submodule commits are rebased as well.

If the update is done via merge, the submodule conflicts are resolved and checked out.
