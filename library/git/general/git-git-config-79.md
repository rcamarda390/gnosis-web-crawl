---
title: "git git-config: Variables (cont. 134)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 134)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-78.md
  - by-subject/git/general/git-git-config-80.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 134).

## Variables (cont. 134)

When negotiating with this remote during git fetch, restrict the commits advertised as "have" lines to only those reachable from refs matching the given patterns. This multi-valued config option behaves like --negotiation-restrict on the command line.

Each value is either an exact ref name (e.g. refs/heads/release) or a glob pattern (e.g. refs/heads/release/*). The pattern syntax is the same as for --negotiation-restrict.

These config values are used as defaults for the --negotiation-restrict command-line option. If --negotiation-restrict (or its synonym --negotiation-tip) is specified on the command line, then the config values are not used.

These values also influence negotiation during git push if push.negotiate is enabled.

Blank values signal to ignore all previous values, allowing a reset of the list from broader config scenarios.   remote.<name>.negotiationInclude

When negotiating with this remote during git fetch, the client advertises a list of commits that exist locally. In repos with many references, this list of "haves" can be truncated. Depending on data shape, dropping certain references may be expensive. This multi-valued config option specifies references, commit hashes, or ref pattern globs whose tips should always be sent as "have" commits during fetch negotiation with this remote.

Each value is either an exact ref name (e.g. refs/heads/release), a commit hash, or a glob pattern (e.g. refs/heads/release/*). The pattern syntax is the same as for --negotiation-include.

These config values are used as defaults for the --negotiation-include command-line option. If --negotiation-include is specified on the command line, then the config values are not used.

This option is additive with the normal negotiation process: the negotiation algorithm still runs and advertises its own selected commits, but the refs matching remote.<name>.negotiationInclude are sent unconditionally on top of those heuristically selected commits.

## Variables (cont. 135)

These values also influence negotiation during git push if push.negotiate is enabled.

Blank values signal to ignore all previous values, allowing a reset of the list from broader config scenarios.   remote.<name>.followRemoteHEAD

When fetching this remote using its default refspec, this setting determines how to handle differences between the remote’s HEAD and the local remotes/<name>/HEAD symbolic-ref. Overrides the value of fetch.followRemoteHEAD. See fetch.followRemoteHEAD for a description of accepted values.

In addition to the values supported by fetch.followRemoteHEAD, this setting may also take on the value "warn-if-not-$branch", which behaves like "warn", but ignores the warning if the remote’s HEAD is remotes/<name>/$branch.   remotes.<group>

The list of remotes which are fetched by "git remote update <group>". See [git-remote[1] ](/docs/git-remote).  repack.useDeltaBaseOffset

By default, [git-repack[1] ](/docs/git-repack) creates packs that use delta-base offset. If you need to share your repository with Git older than version 1.4.4, either directly or via a dumb protocol such as http, then you need to set this option to "false" and repack. Access from old Git versions over the native protocol are unaffected by this option.  repack.packKeptObjects

If set to true, makes git repack act as if --pack-kept-objects was passed. See [git-repack[1] ](/docs/git-repack) for details. Defaults to false normally, but true if a bitmap index is being written (either via --write-bitmap-index or repack.writeBitmaps).  repack.useDeltaIslands

If set to true, makes git repack act as if --delta-islands was passed. Defaults to false.  repack.writeBitmaps
