---
title: "git git-config: Variables (cont. 10)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 10)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-16.md
  - by-subject/git/general/git-git-config-18.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 10).

## Variables (cont. 10)

Tells git branch, git switch and git checkout to set up new branches so that [git-pull[1] ](/docs/git-pull) will appropriately merge from the starting point branch. Note that even if this option is not set, this behavior can be chosen per-branch using the --track and --no-track options. This option defaults to true. The valid settings are:

  false

no automatic setup is done  true

automatic setup is done when the starting point is a remote-tracking branch  always

automatic setup is done when the starting point is either a local branch or remote-tracking branch  inherit

if the starting point has a tracking configuration, it is copied to the new branch  simple

automatic setup is done only when the starting point is a remote-tracking branch and the new branch has the same name as the remote branch.     branch.autoSetupRebase

When a new branch is created with git branch, git switch or git checkout that tracks another branch, this variable tells Git to set up pull to rebase instead of merge (see branch.<name>.rebase). The valid settings are:

  never

rebase is never automatically set to true.  local

rebase is set to true for tracked branches of other local branches.  remote

rebase is set to true for tracked branches of remote-tracking branches.  always

rebase will be set to true for all tracking branches.

See branch.autoSetupMerge for details on how to set up a branch to track another branch. This option defaults to never.   branch.sort

This variable controls the sort ordering of branches when displayed by [git-branch[1] ](/docs/git-branch). Without the --sort=<value> option provided, the value of this variable will be used as the default. See [git-for-each-ref[1] ](/docs/git-for-each-ref) field names for valid values.  branch.<name>.remote

## Variables (cont. 11)

When on branch <name>, it tells git fetch and git push which remote to fetch from or push to. The remote to push to may be overridden with remote.pushDefault (for all branches). The remote to push to, for the current branch, may be further overridden by branch.<name>.pushRemote. If no remote is configured, or if you are not on any branch and there is more than one remote defined in the repository, it defaults to origin for fetching and remote.pushDefault for pushing. Additionally, . (a period) is the current local repository (a dot-repository), see branch.<name>.merge's final note below.  branch.<name>.pushRemote

When on branch <name>, it overrides branch.<name>.remote for pushing. It also overrides remote.pushDefault for pushing from branch <name>. When you pull from one place (e.g. your upstream) and push to another place (e.g. your own publishing repository), you would want to set remote.pushDefault to specify the remote to push to for all branches, and use this option to override it for a specific branch. The value may be the name of a configured remote or a repository URL.  branch.<name>.merge
