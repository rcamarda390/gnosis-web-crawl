---
title: "git git-checkout: OPTIONS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-checkout
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-checkout: OPTIONS."
relates_to:
  - by-subject/git/general/git-git-checkout.md
  - by-subject/git/general/git-git-checkout-3.md
---

# git git-checkout

> Source: https://git-scm.com/docs/git-checkout · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-checkout: OPTIONS.

## OPTIONS

  -q  --quiet

Quiet, suppress feedback messages.  --progress  --no-progress

Progress status is reported on the standard error stream by default when it is attached to a terminal, unless --quiet is specified. This flag enables progress reporting even if not attached to a terminal, regardless of --quiet.  -f  --force

When switching branches, proceed even if the index or the working tree differs from HEAD, and even if there are untracked files in the way. This is used to throw away local changes and any untracked files or directories that are in the way.

When checking out paths from the index, do not fail upon unmerged entries; instead, unmerged entries are ignored.   --ours  --theirs

When checking out paths from the index, check out stage #2 (ours) or #3 (theirs) for unmerged paths.

Note that during git rebase and git pull --rebase, ours and theirs may appear swapped; --ours gives the version from the branch the changes are rebased onto, while --theirs gives the version from the branch that holds your work that is being rebased.

This is because rebase is used in a workflow that treats the history at the remote as the shared canonical one, and treats the work done on the branch you are rebasing as the third-party work to be integrated, and you are temporarily assuming the role of the keeper of the canonical history during the rebase. As the keeper of the canonical history, you need to view the history from the remote as ours (i.e. "our shared canonical history"), while what you did on your side branch as theirs (i.e. "one contributor’s work on top of it").   -b <new-branch>

Create a new branch named <new-branch>, start it at <start-point>, and check the resulting branch out; see [git-branch[1] ](/docs/git-branch) for details.  -B <new-branch>

The same as -b, except that if the branch already exists it resets <branch> to the start point instead of failing.  -t  --track[=(direct|inherit)]

## OPTIONS (cont. 1)

When creating a new branch, set up "upstream" configuration. See --track in [git-branch[1] ](/docs/git-branch) for details. As a convenience, --track without -b implies branch creation.

If no -b option is given, the name of the new branch will be derived from the remote-tracking branch, by looking at the local part of the refspec configured for the corresponding remote, and then stripping the initial part up to the "*". This would tell us to use hack as the local branch when branching off of origin/hack (or remotes/origin/hack, or even refs/remotes/origin/hack). If the given name has no slash, or the above guessing results in an empty name, the guessing is aborted. You can explicitly give a name with -b in such a case.   --no-track

Do not set up "upstream" configuration, even if the branch.autoSetupMerge configuration variable is true.  --guess  --no-guess

If <branch> is not found but there does exist a tracking branch in exactly one remote (call it <remote>) with a matching name, treat as equivalent to

```
$ git checkout -b <branch> --track <remote>/<branch>
```

If the branch exists in multiple remotes and one of them is named by the checkout.defaultRemote configuration variable, we’ll use that one for the purposes of disambiguation, even if the <branch> isn’t unique across all remotes. Set it to e.g. checkout.defaultRemote=origin to always checkout remote branches from there if <branch> is ambiguous but exists on the origin remote. See also checkout.defaultRemote in [git-config[1] ](/docs/git-config).

--guess is the default behavior. Use --no-guess to disable it.

The default behavior can be set via the checkout.guess configuration variable.   -l

Create the new branch’s reflog; see [git-branch[1] ](/docs/git-branch) for details.  -d  --detach
