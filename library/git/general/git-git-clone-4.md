---
title: "git git-clone: OPTIONS (cont. 5)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-clone
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-clone: OPTIONS (cont. 5)."
relates_to:
  - by-subject/git/general/git-git-clone.md
  - by-subject/git/general/git-git-clone-3.md
  - by-subject/git/general/git-git-clone-5.md
---

# git git-clone

> Source: https://git-scm.com/docs/git-clone · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-clone: OPTIONS (cont. 5).

## OPTIONS (cont. 5)

Set a configuration variable in the newly-created repository; this takes effect immediately after the repository is initialized, but before the remote history is fetched or any files checked out. The <key> is in the same format as expected by [git-config[1] ](/docs/git-config) (e.g., core.eol=true). If multiple values are given for the same key, each value will be written to the config file. This makes it safe, for example, to add additional fetch refspecs to the origin remote.

Due to limitations of the current implementation, some configuration variables do not take effect until after the initial fetch and checkout. Configuration variables known to not take effect are: remote.<name>.mirror and remote.<name>.tagOpt. Use the corresponding --mirror and --no-tags options instead.   --depth=<depth>

Create a shallow clone with a history truncated to the specified number of commits. Implies --single-branch unless --no-single-branch is given to fetch the histories near the tips of all branches. If you want to clone submodules shallowly, also pass --shallow-submodules.  --shallow-since=<date>

Create a shallow clone with a history after the specified time.  --shallow-exclude=<ref>

Create a shallow clone with a history, excluding commits reachable from a specified remote branch or tag. This option can be specified multiple times.  --single-branch  --no-single-branch

Clone only the history leading to the tip of a single branch, either specified by the --branch option or the primary branch remote’s HEAD points at. Further fetches into the resulting repository will only update the remote-tracking branch for the branch this option was used for the initial cloning. If the HEAD at the remote did not point at any branch when --single-branch clone was made, no remote-tracking branch is created.  --tags  --no-tags

## OPTIONS (cont. 6)

Control whether or not tags will be cloned. When --no-tags is given, the option will be become permanent by setting the remote.<remote>.tagOpt=--no-tags configuration. This ensures that future git pull and git fetch won’t follow any tags. Subsequent explicit tag fetches will still work (see [git-fetch[1] ](/docs/git-fetch)).

By default, tags are cloned and passing --tags is thus typically a no-op, unless it cancels out a previous --no-tags.

Can be used in conjunction with --single-branch to clone and maintain a branch with no references other than a single cloned branch. This is useful e.g. to maintain minimal clones of the default branch of some repository for search indexing.   --recurse-submodules[=<pathspec>]

After the clone is created, initialize and clone submodules within based on the provided <pathspec>. If no =<pathspec> is provided, all submodules are initialized and cloned. This option can be given multiple times for pathspecs consisting of multiple entries. The resulting clone has submodule.active set to the provided pathspec, or "." (meaning all submodules) if no pathspec is provided.

Submodules are initialized and cloned using their default settings. This is equivalent to running git submodule update --init --recursive <pathspec> immediately after the clone is finished. This option is ignored if the cloned repository does not have a worktree/checkout (i.e. if any of --no-checkout/-n, --bare, or --mirror is given)   --shallow-submodules  --no-shallow-submodules

All submodules which are cloned will be shallow with a depth of 1.  --remote-submodules  --no-remote-submodules

All submodules which are cloned will use the status of the submodule’s remote-tracking branch to update the submodule, rather than the superproject’s recorded SHA-1. Equivalent to passing --remote to git submodule update.  --separate-git-dir=<git-dir>
