---
title: "git git-config: Variables (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-12.md
  - by-subject/git/general/git-git-config-14.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 2).

## Variables (cont. 2)

Shown when [git-push[1] ](/docs/git-push) rejects an update that tries to overwrite a remote ref that points at an object we do not have.  pushNeedsForce

Shown when [git-push[1] ](/docs/git-push) rejects an update that tries to overwrite a remote ref that points at an object that is not a commit-ish, or make the remote ref point at an object that is not a commit-ish.  pushNonFFCurrent

Shown when [git-push[1] ](/docs/git-push) fails due to a non-fast-forward update to the current branch.  pushNonFFMatching

Shown when the user ran [git-push[1] ](/docs/git-push) and pushed "matching refs" explicitly (i.e. used :, or specified a refspec that isn’t the current branch) and it resulted in a non-fast-forward error.  pushRefNeedsUpdate

Shown when [git-push[1] ](/docs/git-push) rejects a forced update of a branch when its remote-tracking ref has updates that we do not have locally.  pushRepoLooksLikeRef

Shown when the repository given to [git-push[1] ](/docs/git-push) is not a configured remote but looks like a <remote>/<branch> ref, suggesting that the remote and branch be given as separate arguments.  pushUnqualifiedRefname

Shown when [git-push[1] ](/docs/git-push) gives up trying to guess based on the source and destination refs what remote ref namespace the source belongs in, but where we can still suggest that the user push to either refs/heads/* or refs/tags/* based on the type of the source object.  pushUpdateRejected

Set this variable to false if you want to disable pushNonFFCurrent, pushNonFFMatching, pushAlreadyExists, pushFetchFirst, pushNeedsForce, and pushRefNeedsUpdate simultaneously.  rebaseTodoError

Shown when there is an error after editing the rebase todo list.  refSyntax

Shown when the user provides an illegal ref name, to tell the user about the ref syntax documentation.  resetNoRefresh

## Variables (cont. 3)

Shown when [git-reset[1] ](/docs/git-reset) takes more than 2 seconds to refresh the index after reset, to tell the user that they can use the --no-refresh option.  resolveConflict

Shown by various commands when conflicts prevent the operation from being performed.  rmHints

Shown on failure in the output of [git-rm[1] ](/docs/git-rm), to give directions on how to proceed from the current state.  sequencerInUse

Shown when a sequencer command is already in progress.  skippedCherryPicks

Shown when [git-rebase[1] ](/docs/git-rebase) skips a commit that has already been cherry-picked onto the upstream branch.  sparseIndexExpanded

Shown when a sparse index is expanded to a full index, which is likely due to an unexpected set of files existing outside of the sparse-checkout.  statusAheadBehind

Shown when [git-status[1] ](/docs/git-status) computes the ahead/behind counts for a local ref compared to its remote tracking ref, and that calculation takes longer than expected. Will not appear if status.aheadBehind is false or the option --no-ahead-behind is given.  statusHints

Show directions on how to proceed from the current state in the output of [git-status[1] ](/docs/git-status), in the template shown when writing commit messages in [git-commit[1] ](/docs/git-commit), and in the help message shown by [git-switch[1] ](/docs/git-switch) or [git-checkout[1] ](/docs/git-checkout) when switching branches.  statusUoption

Shown when [git-status[1] ](/docs/git-status) takes more than 2 seconds to enumerate untracked files, to tell the user that they can use the -u option.  submoduleAlternateErrorStrategyDie

Shown when a submodule.alternateErrorStrategy option configured to "die" causes a fatal error.  submoduleMergeConflict

Advice shown when a non-trivial submodule merge conflict is encountered.  submodulesNotUpdated

Shown when a user runs a submodule command that fails because git submodule update --init was not run.  suggestDetachingHead
