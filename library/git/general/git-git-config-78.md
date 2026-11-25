---
title: "git git-config: Variables (cont. 132)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 132)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-77.md
  - by-subject/git/general/git-git-config-79.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 132).

## Variables (cont. 132)

For remotes that require curl (http, https and ftp), the method to use for authenticating against the proxy in use (probably set in remote.<name>.proxy). See http.proxyAuthMethod.  remote.<name>.fetch

The default set of "refspec" for [git-fetch[1] ](/docs/git-fetch). See [git-fetch[1] ](/docs/git-fetch).  remote.<name>.push

The default set of "refspec" for [git-push[1] ](/docs/git-push). See [git-push[1] ](/docs/git-push).  remote.<name>.mirror

If true, pushing to this remote will automatically behave as if the --mirror option was given on the command line.  remote.<name>.skipDefaultUpdate

A deprecated synonym to remote.<name>.skipFetchAll (if both are set in the configuration files with different values, the value of the last occurrence will be used).  remote.<name>.skipFetchAll

If true, this remote will be skipped when updating using [git-fetch[1] ](/docs/git-fetch), the update subcommand of [git-remote[1] ](/docs/git-remote), and ignored by the prefetch task of git maintenance.  remote.<name>.receivepack

The default program to execute on the remote side when pushing. See option --receive-pack of [git-push[1] ](/docs/git-push).  remote.<name>.uploadpack

The default program to execute on the remote side when fetching. See option --upload-pack of [git-fetch-pack[1] ](/docs/git-fetch-pack).  remote.<name>.tagOpt

Setting this value to --no-tags disables automatic tag following when fetching from remote <name>. Setting it to --tags will fetch every tag from remote <name>, even if they are not reachable from remote branch heads. Passing these flags directly to [git-fetch[1] ](/docs/git-fetch) can override this setting. See options --tags and --no-tags of [git-fetch[1] ](/docs/git-fetch).  remote.<name>.vcs

Setting this to a value <vcs> will cause Git to interact with the remote with the git-remote-<vcs> helper.  remote.<name>.prune

## Variables (cont. 133)

When set to true, fetching from this remote by default will also remove any remote-tracking references that no longer exist on the remote (as if the --prune option was given on the command line). Overrides fetch.prune settings, if any.  remote.<name>.pruneTags

When set to true, fetching from this remote by default will also remove any local tags that no longer exist on the remote if pruning is activated in general via remote.<name>.prune, fetch.prune or --prune. Overrides fetch.pruneTags settings, if any.

See also remote.<name>.prune and the PRUNING section of [git-fetch[1] ](/docs/git-fetch).   remote.<name>.promisor

When set to true, this remote will be used to fetch promisor objects.  remote.<name>.advertisedAs

When a promisor remote is automatically configured using information advertised by a server through the promisor-remote protocol capability (see promisor.acceptFromServerUrl), the server’s originally advertised name is saved in this variable. This is for information, tracing and debugging purposes. Users should not typically modify or create such configuration entries.  remote.<name>.partialclonefilter

The filter that will be applied when fetching from this promisor remote. Changing or clearing this value will only affect fetches for new commits. To fetch associated objects for commits already present in the local object database, use the --refetch option of [git-fetch[1] ](/docs/git-fetch).  remote.<name>.serverOption

The default set of server options used when fetching from this remote. These server options can be overridden by the --server-option= command line arguments.

This is a multi-valued variable, and an empty value can be used in a higher priority configuration file (e.g. .git/config in a repository) to clear the values inherited from a lower priority configuration files (e.g. $HOME/.gitconfig).   remote.<name>.negotiationRestrict
