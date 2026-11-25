---
title: "git git-pull: Options related to fetching (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-pull
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-pull: Options related to fetching (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-pull.md
  - by-subject/git/general/git-git-pull-4.md
  - by-subject/git/general/git-git-pull-6.md
---

# git git-pull

> Source: https://git-scm.com/docs/git-pull · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-pull: Options related to fetching (cont. 1).

## Options related to fetching (cont. 1)

By default, Git will report, to the server, commits reachable from all local refs to find common commits in an attempt to reduce the size of the to-be-received packfile. If specified, Git will only report commits reachable from the given tips. This is useful to speed up fetches when the user knows which local ref is likely to have commits in common with the upstream ref being fetched.

--negotiation-restrict is the preferred name for this option; --negotiation-tip is accepted as a synonym.

This option may be specified more than once; if so, Git will report commits reachable from any of the given commits.

The argument to this option may be a glob on ref names, a ref, or the (possibly abbreviated) SHA-1 of a commit. Specifying a glob is equivalent to specifying this option multiple times, one for each matching ref name.

See also the fetch.negotiationAlgorithm and push.negotiate configuration variables documented in [git-config[1] ](/docs/git-config), and the --negotiate-only option below.   --negotiation-include=(<commit>|<glob>)

Ensure that the commits at the given tips are always sent as "have" lines during fetch negotiation, regardless of what the negotiation algorithm selects. This is useful to guarantee that common history reachable from specific refs is always considered, even when --negotiation-restrict restricts the set of tips or when the negotiation algorithm would otherwise skip them.

This option may be specified more than once; if so, each commit is sent unconditionally.

The argument may be an exact ref name (e.g. refs/heads/release), an object hash, or a glob pattern (e.g. refs/heads/release/{asterisk}). The pattern syntax is the same as for --negotiation-restrict.

If --negotiation-restrict is used, the have set is first restricted by that option and then increased to include the tips specified by --negotiation-include.

## Options related to fetching (cont. 2)

If this option is not specified on the command line, then any remote.<name>.negotiationInclude config values for the current remote are used instead.   --negotiate-only

Do not fetch anything from the server, and instead print the ancestors of the provided --negotiation-restrict= arguments, which we have in common with the server.

This is incompatible with --recurse-submodules=(yes|on-demand). Internally this is used to implement the push.negotiate option, see [git-config[1] ](/docs/git-config).   --dry-run

Show what would be done, without making any changes.  --porcelain

Print the output to standard output in an easy-to-parse format for scripts. See section OUTPUT in [git-fetch[1] ](/docs/git-fetch) for details.

This is incompatible with --recurse-submodules=(yes|on-demand) and takes precedence over the fetch.output config option.   --filter=<filter-spec>

Use the partial clone feature and request that the server sends a subset of reachable objects according to a given object filter. When using --filter, the supplied <filter-spec> is used for the partial fetch.

If --filter=auto is used, the filter specification is determined automatically by combining the filter specifications advertised by the server for the promisor remotes that the client accepts (see [gitprotocol-v2[5] ](/docs/gitprotocol-v2) and the promisor.acceptFromServer configuration option in [git-config[1] ](/docs/git-config)).

For details on all other available filter specifications, see the --filter=<filter-spec> option in [git-rev-list[1] ](/docs/git-rev-list).

For example, --filter=blob:none will filter out all blobs (file contents) until needed by Git. Also, --filter=blob:limit=<size> will filter out all blobs of size at least <size>.   -f  --force

When git fetch is used with <src>:<dst> refspec, it may refuse to update the local branch as discussed in the <refspec> part of the [git-fetch[1] ](/docs/git-fetch) documentation. This option overrides that check.  -k  --keep
