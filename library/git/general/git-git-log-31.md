---
title: "git git-log: CONFIGURATION (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: CONFIGURATION (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-30.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: CONFIGURATION (cont. 1).

## CONFIGURATION (cont. 1)

Set diff format to be used when --diff-merges=on is specified, see --diff-merges in [git-log[1] ](/docs/git-log) for details. Defaults to separate.  log.follow

If true, git log will act as if the --follow option was used when a single <path> is given. This has the same limitations as --follow, i.e. it cannot be used to follow multiple files.  log.graphColors

A list of colors, separated by commas, that can be used to draw history lines in git log --graph.  log.graphIndent

If true, indent visual roots when rendering the graphs with --graph. Set true by default. It can be overriden with --[no-]graph-indent.  log.showRoot

If true, the initial commit will be shown as a big creation event. This is equivalent to a diff against an empty tree. Tools like [git-log[1] ](/docs/git-log) or [git-whatchanged[1] ](/docs/git-whatchanged), which normally hide the root commit will now show it. True by default.  log.showSignature

If true, makes [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), and [git-whatchanged[1] ](/docs/git-whatchanged) assume --show-signature.  log.mailmap

If true, makes [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), and [git-whatchanged[1] ](/docs/git-whatchanged) assume --use-mailmap, otherwise assume --no-use-mailmap. True by default.  notes.mergeStrategy

Which merge strategy to choose by default when resolving notes conflicts. Must be one of manual, ours, theirs, union, or cat_sort_uniq. Defaults to manual. See the "NOTES MERGE STRATEGIES" section of [git-notes[1] ](/docs/git-notes) for more information on each strategy.

This setting can be overridden by passing the --strategy option to [git-notes[1] ](/docs/git-notes).   notes.<name>.mergeStrategy

Which merge strategy to choose when doing a notes merge into refs/notes/<name>. This overrides the more general notes.mergeStrategy. See the "NOTES MERGE STRATEGIES" section in [git-notes[1] ](/docs/git-notes) for more information on the available strategies.  notes.displayRef

## CONFIGURATION (cont. 2)

Which ref (or refs, if a glob or specified more than once), in addition to the default set by core.notesRef or GIT_NOTES_REF, to read notes from when showing commit messages with the git log family of commands.

This setting can be overridden with the GIT_NOTES_DISPLAY_REF environment variable, which must be a colon separated list of refs or globs.

A warning will be issued for refs that do not exist, but a glob that does not match any refs is silently ignored.

This setting can be disabled by the --no-notes option to the [git-log[1] ](/docs/git-log) family of commands, or by the --notes=<ref> option accepted by those commands.

The effective value of core.notesRef (possibly overridden by GIT_NOTES_REF) is also implicitly added to the list of refs to be displayed.   notes.rewrite.<command>

When rewriting commits with <command> (currently amend or rebase), if this variable is false, git will not copy notes from the original to the rewritten commit. Defaults to true. See also notes.rewriteRef below.

This setting can be overridden with the GIT_NOTES_REWRITE_REF environment variable, which must be a colon separated list of refs or globs.   notes.rewriteMode

When copying notes during a rewrite (see the notes.rewrite.<command> option), determines what to do if the target commit already has a note. Must be one of overwrite, concatenate, cat_sort_uniq, or ignore. Defaults to concatenate.

This setting can be overridden with the GIT_NOTES_REWRITE_MODE environment variable.   notes.rewriteRef

When copying notes during a rewrite, specifies the (fully qualified) ref whose notes should be copied. May be a glob, in which case notes in all matching refs will be copied. You may also specify this configuration several times.

Does not have a default value; you must configure this variable to enable note rewriting. Set it to refs/notes/commits to enable rewriting for the default commit notes.

## CONFIGURATION (cont. 3)

Can be overridden with the GIT_NOTES_REWRITE_REF environment variable. See notes.rewrite.<command> above for a further description of its format.

## GIT

Part of the [git[1] ](/docs/git) suite

### log
