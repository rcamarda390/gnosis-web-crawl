---
title: "git git-config: Variables (cont. 154)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 154)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-88.md
  - by-subject/git/general/git-git-config-90.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 154).

## Variables (cont. 154)

For example, if the value for this option is %=$, then only lines using the format <key><sep><value> with <sep> containing %, = or $ and then spaces will be considered trailers. And % will be the default separator used, so by default trailers will appear like: <key>% <value> (one percent sign and one space will appear between the key and the value).   trailer.where

This option tells where a new trailer will be added.

This can be end, which is the default, start, after or before.

If it is end, then each new trailer will appear at the end of the existing trailers.

If it is start, then each new trailer will appear at the start, instead of the end, of the existing trailers.

If it is after, then each new trailer will appear just after the last trailer with the same <key>.

If it is before, then each new trailer will appear just before the first trailer with the same <key>.   trailer.ifexists

This option makes it possible to choose what action will be performed when there is already at least one trailer with the same <key> in the input.

The valid values for this option are: addIfDifferentNeighbor (this is the default), addIfDifferent, add, replace or doNothing.

With addIfDifferentNeighbor, a new trailer will be added only if no trailer with the same (<key>, <value>) pair is above or below the line where the new trailer will be added.

With addIfDifferent, a new trailer will be added only if no trailer with the same (<key>, <value>) pair is already in the input.

With add, a new trailer will be added, even if some trailers with the same (<key>, <value>) pair are already in the input.

With replace, an existing trailer with the same <key> will be deleted and the new trailer will be added. The deleted trailer will be the closest one (with the same <key>) to the place where the new one will be added.

With doNothing, nothing will be done; that is no new trailer will be added if there is already one with the same <key> in the input.   trailer.ifmissing

## Variables (cont. 155)

This option makes it possible to choose what action will be performed when there is not yet any trailer with the same <key> in the input.

The valid values for this option are: add (this is the default) and doNothing.

With add, a new trailer will be added.

With doNothing, nothing will be done.   trailer.<key-alias>.key

Defines a <key-alias> for the <key>. The <key-alias> must be a prefix (case does not matter) of the <key>. For example, in git config trailer.ack.key "Acked-by" the Acked-by is the <key> and the ack is the <key-alias>. This configuration allows the shorter --trailer "ack:..." invocation on the command line using the "ack" <key-alias> instead of the longer --trailer "Acked-by:...".

At the end of the <key>, a separator can appear and then some space characters. By default the only valid separator is :, but this can be changed using the trailer.separators config variable.

If there is a separator in the key, then it overrides the default separator when adding the trailer.   trailer.<key-alias>.where

This option takes the same values as the trailer.where configuration variable and it overrides what is specified by that option for trailers with the specified <key-alias>.  trailer.<key-alias>.ifexists

This option takes the same values as the trailer.ifexists configuration variable and it overrides what is specified by that option for trailers with the specified <key-alias>.  trailer.<key-alias>.ifmissing

This option takes the same values as the trailer.ifmissing configuration variable and it overrides what is specified by that option for trailers with the specified <key-alias>.  trailer.<key-alias>.command

Deprecated in favor of trailer.<key-alias>.cmd. This option behaves in the same way as trailer.<key-alias>.cmd, except that it doesn’t pass anything as argument to the specified command. Instead the first occurrence of substring $ARG is replaced by the <value> that would be passed as argument.
