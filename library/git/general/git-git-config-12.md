---
title: "git git-config: Variables"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-11.md
  - by-subject/git/general/git-git-config-13.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables.

## Variables

Note that this list is non-comprehensive and not necessarily complete. For command-specific variables, you will find a more detailed description in the appropriate manual page.

Other git-related tools may and do use their own variables. When inventing new variables for use in your own tool, make sure their names do not conflict with those that are used by Git itself and other popular tools, and describe them in your documentation.

  add.ignoreErrors  add.ignore-errors (deprecated)

Tells git add to continue adding files when some files cannot be added due to indexing errors. Equivalent to the --ignore-errors option of [git-add[1] ](/docs/git-add). add.ignore-errors is deprecated, as it does not follow the usual naming convention for configuration variables.  advice.*

These variables control various optional help messages designed to aid new users. When left unconfigured, Git will give the message alongside instructions on how to squelch it. You can tell Git that you have understood the issue and no longer need a specific help message by setting the corresponding variable to false.

As they are intended to help human users, these messages are output to the standard error. When tools that run Git as a subprocess find them disruptive, they can set GIT_ADVICE=0 in the environment to squelch all advice messages.

  addEmbeddedRepo

Shown when the user accidentally adds one git repo inside of another.  addEmptyPathspec

Shown when the user runs git add without providing the pathspec parameter.  addIgnoredFile

Shown when the user attempts to add an ignored file to the index.  amWorkDir

Shown when [git-am[1] ](/docs/git-am) fails to apply a patch file, to tell the user the location of the file.  ambiguousFetchRefspec

Shown when a fetch refspec for multiple remotes maps to the same remote-tracking branch namespace and causes branch tracking set-up to fail.  checkoutAmbiguousRemoteBranchName

## Variables (cont. 1)

Shown when the argument to [git-checkout[1] ](/docs/git-checkout) and [git-switch[1] ](/docs/git-switch) ambiguously resolves to a remote tracking branch on more than one remote in situations where an unambiguous argument would have otherwise caused a remote-tracking branch to be checked out. See the checkout.defaultRemote configuration variable for how to set a given remote to be used by default in some situations where this advice would be printed.  commitBeforeMerge

Shown when [git-merge[1] ](/docs/git-merge) refuses to merge to avoid overwriting local changes.  detachedHead

Shown when the user uses [git-switch[1] ](/docs/git-switch) or [git-checkout[1] ](/docs/git-checkout) to move to the detached HEAD state, to tell the user how to create a local branch after the fact.  diverging

Shown when a fast-forward is not possible.  fetchRemoteHEADWarn

Shown when [git-fetch[1] ](/docs/git-fetch) reveals that a remote HEAD differs from what is set locally and the user has opted into receiving a warning in this situation.  fetchShowForcedUpdates

Shown when [git-fetch[1] ](/docs/git-fetch) takes a long time to calculate forced updates after ref updates, or to warn that the check is disabled.  forceDeleteBranch

Shown when the user tries to delete a not fully merged branch without the force option set.  ignoredHook

Shown when a hook is ignored because the hook is not set as executable.  implicitIdentity

Shown when the user’s information is guessed from the system username and domain name, to tell the user how to set their identity configuration.  mergeConflict

Shown when various commands stop because of conflicts.  nestedTag

Shown when a user attempts to recursively tag a tag object.  pushAlreadyExists

Shown when [git-push[1] ](/docs/git-push) rejects an update that does not qualify for fast-forwarding (e.g., a tag.)  pushFetchFirst
