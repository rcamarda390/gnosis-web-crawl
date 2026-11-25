---
title: "git git-config: Variables (cont. 112)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 112)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-67.md
  - by-subject/git/general/git-git-config-69.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 112).

## Variables (cont. 112)

Specifies a ref hierarchy (e.g., "refs/heads/"); can be given multiple times to specify more than one hierarchy. When selecting which commits will receive bitmaps, prefer a commit at the tip of a reference that is contained in any of the configured hierarchies.

Note that setting this configuration to refs/foo/ does not mean that the commits at the tips of refs/foo/bar and refs/foo/baz will necessarily be selected. This is because commits are selected for bitmaps from within a series of windows of variable length.

If a commit at the tip of any reference which is a suffix of any value of this configuration is seen in a window, it is immediately given preference over any other commit in that window.   pack.writeBitmaps (deprecated)

This is a deprecated synonym for repack.writeBitmaps.  pack.writeBitmapHashCache

When true, git will include a "hash cache" section in the bitmap index (if one is written). This cache can be used to feed git’s delta heuristics, potentially leading to better deltas between bitmapped and non-bitmapped objects (e.g., when serving a fetch between an older, bitmapped pack and objects that have been pushed since the last gc). The downside is that it consumes 4 bytes per object of disk space. Defaults to true.

When writing a multi-pack reachability bitmap, no new namehashes are computed; instead, any namehashes stored in an existing bitmap are permuted into their appropriate location when writing a new bitmap.   pack.writeBitmapLookupTable

When true, Git will include a "lookup table" section in the bitmap index (if one is written). This table is used to defer loading individual bitmaps as late as possible. This can be beneficial in repositories that have relatively large bitmap indexes. Defaults to false.  pack.readReverseIndex

## Variables (cont. 113)

When true, git will read any .rev file(s) that may be available (see: [gitformat-pack[5] ](/docs/gitformat-pack)). When false, the reverse index will be generated from scratch and stored in memory. Defaults to true.  pack.writeReverseIndex

When true, git will write a corresponding .rev file (see: [gitformat-pack[5] ](/docs/gitformat-pack)) for each new packfile that it writes in all places except for [git-fast-import[1] ](/docs/git-fast-import) and in the bulk checkin mechanism. Defaults to true.  pager.<cmd>

If the value is boolean, turns on or off pagination of the output of a particular Git subcommand when writing to a tty. Otherwise, turns on pagination for the subcommand using the pager specified by the value of pager.<cmd>. If --paginate or --no-pager is specified on the command line, it takes precedence over this option. To disable pagination for all commands, set core.pager or GIT_PAGER to cat.  pretty.<name>

Alias for a --pretty= format string, as specified in [git-log[1] ](/docs/git-log). Any aliases defined here can be used just as the built-in pretty formats could. For example, running git config pretty.changelog "format:* %H %s" would cause the invocation git log --pretty=changelog to be equivalent to running git log "--pretty=format:* %H %s". Note that an alias with the same name as a built-in format will be silently ignored.  promisor.quiet

If set to "true" assume --quiet when fetching additional objects for a partial clone.  promisor.advertise

If set to "true", a server will use the "promisor-remote" capability, see [gitprotocol-v2[5] ](/docs/gitprotocol-v2), to advertise the promisor remotes it is using, if it uses some. Default is "false", which means the "promisor-remote" capability is not advertised.  promisor.sendFields
