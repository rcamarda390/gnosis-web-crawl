---
title: "git git-rebase: OPTIONS (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-rebase
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-rebase: OPTIONS (cont. 4)."
relates_to:
  - by-subject/git/general/git-git-rebase.md
  - by-subject/git/general/git-git-rebase-4.md
  - by-subject/git/general/git-git-rebase-6.md
---

# git git-rebase

> Source: https://git-scm.com/docs/git-rebase · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-rebase: OPTIONS (cont. 4).

## OPTIONS (cont. 4)

Individually replay all rebased commits instead of fast-forwarding over the unchanged ones. This ensures that the entire history of the rebased branch is composed of new commits.

You may find this helpful after reverting a topic branch merge, as this option recreates the topic branch with fresh commits so it can be remerged successfully without needing to "revert the reversion" (see the [revert-a-faulty-merge How-To](https://git-scm.com/docs/howto/revert-a-faulty-merge) for details).   --fork-point  --no-fork-point

Use reflog to find a better common ancestor between <upstream> and <branch> when calculating which commits have been introduced by <branch>.

When --fork-point is active, fork_point will be used instead of <upstream> to calculate the set of commits to rebase, where fork_point is the result of git merge-base --fork-point <upstream> <branch> command (see [git-merge-base[1] ](/docs/git-merge-base)). If fork_point ends up being empty, the <upstream> will be used as a fallback.

If <upstream> or --keep-base is given on the command line, then the default is --no-fork-point, otherwise the default is --fork-point. See also rebase.forkpoint in [git-config[1] ](/docs/git-config).

If your branch was based on <upstream> but <upstream> was rewound and your branch contains commits which were dropped, this option can be used with --keep-base in order to drop those commits from your branch.

See also INCOMPATIBLE OPTIONS below.   --ignore-whitespace

Ignore whitespace differences when trying to reconcile differences. Currently, each backend implements an approximation of this behavior:

  apply backend

When applying a patch, ignore changes in whitespace in context lines. Unfortunately, this means that if the "old" lines being replaced by the patch differ only in whitespace from the existing file, you will get a merge conflict instead of a successful patch application.  merge backend

## OPTIONS (cont. 5)

Treat lines with only whitespace changes as unchanged when merging. Unfortunately, this means that any patch hunks that were intended to modify whitespace and nothing else will be dropped, even if the other side had no changes that conflicted.     --whitespace=<option>

This flag is passed to the git apply program (see [git-apply[1] ](/docs/git-apply)) that applies the patch. Implies --apply.

See also INCOMPATIBLE OPTIONS below.   --committer-date-is-author-date

Instead of using the current time as the committer date, use the author date of the commit being rebased as the committer date. This option implies --force-rebase.

|    Warning  |   The history walking machinery assumes that commits have non-decreasing commit timestamps. You should consider if you really need to use this option. Then you should only use this option to override the committer date when rebasing commits on top of a base which commit is older (in terms of the commit date) than the oldest commit you are applying (in terms of the author date).  |      --ignore-date  --reset-author-date

Instead of using the author date of the original commit, use the current time as the author date of the rebased commit. This option implies --force-rebase.

See also INCOMPATIBLE OPTIONS below.   --signoff

Add a Signed-off-by trailer to all the rebased commits. Note that if --interactive is given then only commits marked to be picked, edited or reworded will have the trailer added.

See also INCOMPATIBLE OPTIONS below.   --trailer=<trailer>

Append the given trailer to every rebased commit message, processed via [git-interpret-trailers[1] ](/docs/git-interpret-trailers). This option implies --force-rebase.

See also INCOMPATIBLE OPTIONS below.   -i  --interactive

Make a list of the commits which are about to be rebased. Let the user edit that list before rebasing. This mode can also be used to split commits (see SPLITTING COMMITS below).
