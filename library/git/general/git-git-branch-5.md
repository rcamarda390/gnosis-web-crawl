---
title: "git git-branch: OPTIONS (cont. 5)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-branch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-branch: OPTIONS (cont. 5)."
relates_to:
  - by-subject/git/general/git-git-branch.md
  - by-subject/git/general/git-git-branch-4.md
  - by-subject/git/general/git-git-branch-6.md
---

# git git-branch

> Source: https://git-scm.com/docs/git-branch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-branch: OPTIONS (cont. 5).

## OPTIONS (cont. 5)

Only list branches whose configured upstream matches <branch>. The argument can be a ref (e.g. origin/main, master), a remote name like origin for the branch its origin/HEAD points at, or a shell-style glob (e.g. origin/*'). The option can be repeated to widen the filter. Implies --list.  --points-at <object>

Only list branches of <object>.  --format <format>

A string that interpolates %(fieldname) from a branch ref being shown and the object it points at. <format> is the same as that of [git-for-each-ref[1] ](/docs/git-for-each-ref).  <branch-name>

The name of the branch to create or delete. The new branch name must pass all checks defined by [git-check-ref-format[1] ](/docs/git-check-ref-format). Some of these checks may restrict the characters allowed in a branch name.  <start-point>

The new branch head will point to this commit. It may be given as a branch name, a commit-id, or a tag. If this option is omitted, the current HEAD will be used instead.  <old-branch>

The name of an existing branch. If this option is omitted, the name of the current branch will be used instead.  <new-branch>

The new name for an existing branch. The same restrictions as for <branch-name> apply.

## CONFIGURATION

pager.branch is only respected when listing branches, i.e., when --list is used or implied. The default is to use a pager. See [git-config[1] ](/docs/git-config).

Everything above this line in this section isn’t included from the [git-config[1] ](/docs/git-config) documentation. The content that follows is the same as what’s found there:

  branch.autoSetupMerge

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
