---
title: "git git-switch: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-switch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-switch: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-switch.md
  - by-subject/git/general/git-git-switch-3.md
---

# git git-switch

> Source: https://git-scm.com/docs/git-switch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-switch: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

If the branch exists in multiple remotes and one of them is named by the checkout.defaultRemote configuration variable, we’ll use that one for the purposes of disambiguation, even if the <branch> isn’t unique across all remotes. Set it to e.g. checkout.defaultRemote=origin to always checkout remote branches from there if <branch> is ambiguous but exists on the origin remote. See also checkout.defaultRemote in [git-config[1] ](/docs/git-config).

--guess is the default behavior. Use --no-guess to disable it.

The default behavior can be set via the checkout.guess configuration variable.   -f  --force

An alias for --discard-changes.  --discard-changes

Proceed even if the index or the working tree differs from HEAD. Both the index and working tree are restored to match the switching target. If --recurse-submodules is specified, submodule content is also restored to match the switching target. This is used to throw away local changes.  -m  --merge

If you have local modifications to one or more files that are different between the current branch and the branch to which you are switching, the command normally refuses to switch branches in order to preserve your modifications in context. However, with this option, the conflicting local changes are automatically stashed before the switch and reapplied afterwards. If the local changes do not overlap with the differences between branches, the switch proceeds without stashing. If reapplying the stash results in conflicts, the entry is saved to the stash list. Resolve the conflicts and run git stash drop when done, or clear the working tree (e.g. with git reset --hard) before running git stash pop later to re-apply your changes.  --conflict=<style>

The same as --merge option above, but changes the way the conflicting hunks are presented, overriding the merge.conflictStyle configuration variable. Possible values are merge (default), diff3, and zdiff3.  -q  --quiet

## OPTIONS (cont. 2)

Quiet, suppress feedback messages.  --progress  --no-progress

Progress status is reported on the standard error stream by default when it is attached to a terminal, unless --quiet is specified. This flag enables progress reporting even if not attached to a terminal, regardless of --quiet.  -t  --track[ (direct|inherit)]

When creating a new branch, set up "upstream" configuration. -c is implied. See --track in [git-branch[1] ](/docs/git-branch) for details.

If no -c option is given, the name of the new branch will be derived from the remote-tracking branch, by looking at the local part of the refspec configured for the corresponding remote, and then stripping the initial part up to the "*". This would tell us to use hack as the local branch when branching off of origin/hack (or remotes/origin/hack, or even refs/remotes/origin/hack). If the given name has no slash, or the above guessing results in an empty name, the guessing is aborted. You can explicitly give a name with -c in such a case.   --no-track

Do not set up "upstream" configuration, even if the branch.autoSetupMerge configuration variable is true.  --orphan <new-branch>

Create a new unborn branch, named <new-branch>. All tracked files are removed.  --ignore-other-worktrees

git switch refuses when the wanted ref is already checked out by another worktree. This option makes it check the ref out anyway. In other words, the ref can be held by more than one worktree.  --recurse-submodules  --no-recurse-submodules

Using --recurse-submodules will update the content of all active submodules according to the commit recorded in the superproject. If nothing (or --no-recurse-submodules) is used, submodules working trees will not be updated. Just like [git-submodule[1] ](/docs/git-submodule), this will detach HEAD of the submodules.
