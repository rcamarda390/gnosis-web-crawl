---
title: "git git-clone: OPTIONS (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-clone
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-clone: OPTIONS (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-clone.md
  - by-subject/git/general/git-git-clone-2.md
  - by-subject/git/general/git-git-clone-4.md
---

# git git-clone

> Source: https://git-scm.com/docs/git-clone · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-clone: OPTIONS (cont. 3).

## OPTIONS (cont. 3)

Make a bare Git repository. That is, instead of creating <directory> and placing the administrative files in <directory>/.git, make the <directory> itself the $GIT_DIR. This obviously implies the --no-checkout because there is nowhere to check out the working tree. Also the branch heads at the remote are copied directly to corresponding local branch heads, without mapping them to refs/remotes/origin/. When this option is used, neither remote-tracking branches nor the related configuration variables are created.  --sparse

Employ a sparse-checkout, with only files in the toplevel directory initially being present. The [git-sparse-checkout[1] ](/docs/git-sparse-checkout) command can be used to grow the working directory as needed.  --filter=<filter-spec>

Use the partial clone feature and request that the server sends a subset of reachable objects according to a given object filter. When using --filter, the supplied <filter-spec> is used for the partial clone filter.

If --filter=auto is used the filter specification is determined automatically through the promisor-remote protocol (see [gitprotocol-v2[5] ](/docs/gitprotocol-v2)) by combining the filter specifications advertised by the server for the promisor remotes that the client accepts (see the promisor.acceptFromServer configuration option in [git-config[1] ](/docs/git-config)). This allows the server to suggest the optimal filter for the available promisor remotes.

As with other filter specifications, the "auto" value is persisted in the configuration. This ensures that future fetches will continue to adapt to the server’s current recommendation.

For details on all other available filter specifications, see the --filter=<filter-spec> option in [git-rev-list[1] ](/docs/git-rev-list).

For example, --filter=blob:none will filter out all blobs (file contents) until needed by Git. Also, --filter=blob:limit=<size> will filter out all blobs of size at least <size>.   --also-filter-submodules

## OPTIONS (cont. 4)

Also apply the partial clone filter to any submodules in the repository. Requires --filter and --recurse-submodules. This can be turned on by default by setting the clone.filterSubmodules config option.  --mirror

Set up a mirror of the source repository. This implies --bare. Compared to --bare, --mirror not only maps local branches of the source to local branches of the target, it maps all refs (including remote-tracking branches, notes etc.) and sets up a refspec configuration such that all these refs are overwritten by a git remote update in the target repository.  -o<name>  --origin=<name>

Instead of using the remote name origin to keep track of the upstream repository, use <name>. Overrides clone.defaultRemoteName from the config.  -b<name>  --branch=<name>

Point the newly created HEAD to <name> branch instead of the branch pointed to by the cloned repository’s HEAD. In a non-bare repository, this is the branch that will be checked out. --branch can also take tags and detaches the HEAD at that commit in the resulting repository.  --revision=<rev>

Create a new repository, and fetch the history leading to the given revision <rev> (and nothing else), without making any remote-tracking branch, and without making any local branch, and detach HEAD to <rev>. The argument can be a ref name (e.g. refs/heads/main or refs/tags/v1.0) that peels down to a commit, or a hexadecimal object name. This option is incompatible with --branch and --mirror.  -u<upload-pack>  --upload-pack=<upload-pack>

Specify a non-default path for the command run on the other end when the repository to clone from is accessed via ssh.  --template=<template-directory>

Specify the directory from which templates will be used; (See the "TEMPLATE DIRECTORY" section of [git-init[1] ](/docs/git-init).)  -c<key>=<value>  --config=<key>=<value>
