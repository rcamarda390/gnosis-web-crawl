---
title: "git git-fetch"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-fetch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-fetch."
relates_to:
  - by-subject/git/general/git-git-fetch-2.md
---

# git git-fetch

> Source: https://git-scm.com/docs/git-fetch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-fetch.

## NAME

git-fetch - Download objects and refs from another repository

## SYNOPSIS

```
git fetch [<options>] [<repository> [<refspec>…​]]
git fetch [<options>] <group>
git fetch --multiple [<options>] [(<repository>|<group>)…​]
git fetch --all [<options>]
```

## DESCRIPTION

Fetch branches and/or tags (collectively, "refs") from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated (see the description of <refspec> below for ways to control this behavior).

By default, any tag that points into the histories being fetched is also fetched; the effect is to fetch tags that point at branches that you are interested in. This default behavior can be changed by using the --tags or --no-tags options or by configuring remote.<name>.tagOpt. By using a refspec that fetches tags explicitly, you can fetch tags that do not point into branches you are interested in as well.

git fetch can fetch from either a single named repository or URL, or from several repositories at once if <group> is given and there is a remotes.<group> entry in the configuration file. (See [git-config[1] ](/docs/git-config)).

When no remote is specified, by default the origin remote will be used, unless there’s an upstream branch configured for the current branch.

The names of refs that are fetched, together with the object names they point at, are written to .git/FETCH_HEAD. This information may be used by scripts or other git commands, such as [git-pull[1] ](/docs/git-pull).

## OPTIONS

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
