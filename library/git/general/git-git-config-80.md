---
title: "git git-config: Variables (cont. 136)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 136)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-79.md
  - by-subject/git/general/git-git-config-81.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 136).

## Variables (cont. 136)

When true, git will write a bitmap index when packing all objects to disk (e.g., when git repack -a is run). This index can speed up the "counting objects" phase of subsequent packs created for clones and fetches, at the cost of some disk space and extra time spent on the initial repack. This has no effect if multiple packfiles are created. Defaults to true on bare repos, false otherwise.  repack.updateServerInfo

If set to false, [git-repack[1] ](/docs/git-repack) will not run [git-update-server-info[1] ](/docs/git-update-server-info). Defaults to true. Can be overridden when true by the -n option of [git-repack[1] ](/docs/git-repack).  repack.cruftWindow  repack.cruftWindowMemory  repack.cruftDepth  repack.cruftThreads

Parameters used by [git-pack-objects[1] ](/docs/git-pack-objects) when generating a cruft pack and the respective parameters are not given over the command line. See similarly named pack.* configuration variables for defaults and meaning.  repack.midxMustContainCruft

When set to true, [git-repack[1] ](/docs/git-repack) will unconditionally include cruft pack(s), if any, in the multi-pack index when invoked with --write-midx. When false, cruft packs are only included in the MIDX when necessary (e.g., because they might be required to form a reachability closure with MIDX bitmaps). Defaults to true.  repack.midxSplitFactor

The factor used in the geometric merging condition when compacting incremental MIDX layers during git repack when invoked with the --write-midx=incremental option.

Adjacent layers are merged when the accumulated object count of the newer layer exceeds 1/<N> of the object count of the next deeper layer. Must be at least 2. Defaults to 2.   repack.midxNewLayerThreshold

The minimum number of packs in the tip MIDX layer before those packs are considered as candidates for geometric repacking during git repack --write-midx=incremental.

## Variables (cont. 137)

When the tip layer has fewer packs than this threshold, those packs are excluded from the geometric repack entirely, and are thus left unmodified. Must be at least 1. Defaults to 8.   replay.refAction

Specifies the default mode for handling reference updates. The value can be:

  update

(default) Update refs directly using an atomic transaction.  print

Output update-ref commands for pipeline use.

See --ref-action in [git-replay[1] ](/docs/git-replay) for details.   rerere.autoUpdate

When set to true, git-rerere updates the index with the resulting contents after it cleanly resolves conflicts using previously recorded resolutions. Defaults to false.  rerere.enabled

Activate recording of resolved conflicts, so that identical conflict hunks can be resolved automatically, should they be encountered again. By default, [git-rerere[1] ](/docs/git-rerere) is enabled if there is an rr-cache directory under the $GIT_DIR, e.g. if "rerere" was previously used in the repository.  revert.reference

Setting this variable to true makes git revert behave as if the --reference option is given.  safe.bareRepository

Specifies which bare repositories Git will work with. The currently supported values are:

-

all: Git works with all bare repositories. This is the default in Git 2.x.
-

explicit: Git only works with bare repositories specified via the top-level --git-dir command-line option, or the GIT_DIR environment variable (see [git[1] ](/docs/git)). This will be the default in Git 3.0.

If you do not use bare repositories in your workflow, then it may be beneficial to set safe.bareRepository to explicit in your global config. This will protect you from attacks that involve cloning a repository that contains a bare repository and running a Git command within that directory.

If you use bare repositories regularly and want to preserve the current behavior after upgrading to Git 3.0, set safe.bareRepository to all in your global or system config.
