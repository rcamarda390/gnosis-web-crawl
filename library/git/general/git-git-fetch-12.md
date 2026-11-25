---
title: "git git-fetch: CONFIGURATION"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-fetch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-fetch: CONFIGURATION."
relates_to:
  - by-subject/git/general/git-git-fetch.md
  - by-subject/git/general/git-git-fetch-11.md
  - by-subject/git/general/git-git-fetch-13.md
---

# git git-fetch

> Source: https://git-scm.com/docs/git-fetch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-fetch: CONFIGURATION.

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  fetch.recurseSubmodules

This option controls whether git fetch (and the underlying fetch in git pull) will recursively fetch into populated submodules. This option can be set either to a boolean value or to on-demand. Setting it to a boolean changes the behavior of fetch and pull to recurse unconditionally into submodules when set to true or to not recurse at all when set to false. When set to on-demand, fetch and pull will only recurse into a populated submodule when its superproject retrieves a commit that updates the submodule’s reference. Defaults to on-demand, or to the value of submodule.recurse if set.  fetch.fsckObjects

If it is set to true, git-fetch-pack will check all fetched objects. See transfer.fsckObjects for what’s checked. Defaults to false. If not set, the value of transfer.fsckObjects is used instead.  fetch.fsck.<msg-id>

Acts like fsck.<msg-id>, but is used by [git-fetch-pack[1] ](/docs/git-fetch-pack) instead of [git-fsck[1] ](/docs/git-fsck). See the fsck.<msg-id> documentation for details.  fetch.fsck.skipList

Acts like fsck.skipList, but is used by [git-fetch-pack[1] ](/docs/git-fetch-pack) instead of [git-fsck[1] ](/docs/git-fsck). See the fsck.skipList documentation for details.  fetch.unpackLimit

If the number of objects fetched over the Git native transfer is below this limit, then the objects will be unpacked into loose object files. However if the number of received objects equals or exceeds this limit then the received pack will be stored as a pack, after adding any missing delta bases. Storing the pack from a push can make the push operation complete faster, especially on slow filesystems. If not set, the value of transfer.unpackLimit is used instead.  fetch.prune

## CONFIGURATION (cont. 1)

If true, fetch will automatically behave as if the --prune option was given on the command line. See also remote.<name>.prune and the PRUNING section of [git-fetch[1] ](/docs/git-fetch).  fetch.pruneTags

If true, fetch will automatically behave as if the refs/tags/*:refs/tags/* refspec was provided when pruning, if not set already. This allows for setting both this option and fetch.prune to maintain a 1=1 mapping to upstream refs. See also remote.<name>.pruneTags and the PRUNING section of [git-fetch[1] ](/docs/git-fetch).  fetch.all

If true, fetch will attempt to update all available remotes. This behavior can be overridden by passing --no-all or by explicitly specifying one or more remote(s) to fetch from. Defaults to false.  fetch.output

Control how ref update status is printed. Valid values are full and compact. Default value is full. See the OUTPUT section in [git-fetch[1] ](/docs/git-fetch) for details.  fetch.negotiationAlgorithm

Control how information about the commits in the local repository is sent when negotiating the contents of the packfile to be sent by the server. Set to consecutive to use an algorithm that walks over consecutive commits checking each one. Set to skipping to use an algorithm that skips commits in an effort to converge faster, but may result in a larger-than-necessary packfile; or set to noop to not send any information at all, which will almost certainly result in a larger-than-necessary packfile, but will skip the negotiation step. Set to default to override settings made previously and use the default behaviour. The default is normally consecutive, but if feature.experimental is true, then the default is skipping. Unknown values will cause git fetch to error out.

See also the --negotiate-only and --negotiation-restrict options to [git-fetch[1] ](/docs/git-fetch).   fetch.showForcedUpdates
