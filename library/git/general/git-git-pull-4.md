---
title: "git git-pull: Options related to merging (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-pull
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-pull: Options related to merging (cont. 4)."
relates_to:
  - by-subject/git/general/git-git-pull.md
  - by-subject/git/general/git-git-pull-3.md
  - by-subject/git/general/git-git-pull-5.md
---

# git git-pull

> Source: https://git-scm.com/docs/git-pull · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-pull: Options related to merging (cont. 4).

## Options related to merging (cont. 4)

rebase the current branch on top of the upstream branch after fetching. If there is a remote-tracking branch corresponding to the upstream branch and the upstream branch was rebased since last fetched, the rebase uses that information to avoid rebasing non-local changes. This is the default.  merges

rebase using git rebase --rebase-merges so that the local merge commits are included in the rebase (see [git-rebase[1] ](/docs/git-rebase) for details).  false

merge the upstream branch into the current branch.  interactive

enable the interactive mode of rebase.

See pull.rebase, branch.<name>.rebase and branch.autoSetupRebase in [git-config[1] ](/docs/git-config) if you want to make git pull always use --rebase instead of merging.

+

|    Note  |   This is a potentially dangerous mode of operation. It rewrites history, which does not bode well when you published that history already. Do not use this option unless you have read [git-rebase[1] ](/docs/git-rebase) carefully.  |      --no-rebase

This is shorthand for --rebase=false.

## Options related to fetching

  --all  --no-all

Fetch all remotes, except for the ones that have the remote.<name>.skipFetchAll configuration variable set. This overrides the configuration variable fetch.all.  -a  --append

Append ref names and object names of fetched refs to the existing contents of .git/FETCH_HEAD. Without this option old data in .git/FETCH_HEAD will be overwritten.  --atomic

Use an atomic transaction to update local refs. Either all refs are updated, or on error, no refs are updated.  --depth=<depth>

Limit fetching to the specified number of commits from the tip of each remote branch history. If fetching to a shallow repository created by git clone with --depth=<depth> option (see [git-clone[1] ](/docs/git-clone)), deepen or shorten the history to the specified number of commits. Tags for the deepened commits are not fetched.  --deepen=<depth>

Similar to --depth, except it specifies the number of commits from the current shallow boundary instead of from the tip of each remote branch history.  --shallow-since=<date>

Deepen or shorten the history of a shallow repository to include all reachable commits after <date>.  --shallow-exclude=<ref>

Deepen or shorten the history of a shallow repository to exclude commits reachable from a specified remote branch or tag. This option can be specified multiple times.  --unshallow

If the source repository is complete, convert a shallow repository to a complete one, removing all the limitations imposed by shallow repositories.

If the source repository is shallow, fetch as much as possible so that the current repository has the same history as the source repository.   --update-shallow

By default when fetching from a shallow repository, git fetch refuses refs that require updating .git/shallow. This option updates .git/shallow and accepts such refs.  --negotiation-restrict=(<commit>|<glob>)  --negotiation-tip=(<commit>|<glob>)
