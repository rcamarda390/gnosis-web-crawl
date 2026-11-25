---
title: "git git-cherry-pick: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-cherry-pick
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-cherry-pick: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-cherry-pick.md
  - by-subject/git/general/git-git-cherry-pick-3.md
---

# git git-cherry-pick

> Source: https://git-scm.com/docs/git-cherry-pick · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-cherry-pick: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

Usually the command automatically creates a sequence of commits. This flag applies the changes necessary to cherry-pick each named commit to your working tree and the index, without making any commit. In addition, when this option is used, your index does not have to match the HEAD commit. The cherry-pick is done against the beginning state of your index.

This is useful when cherry-picking more than one commits' effect to your index in a row.

This option does not record CHERRY_PICK_HEAD, so a plain git commit afterwards records you as the author. That is by design: what you are building is your own work, which you keep changing before committing, rather than a reproduction of the original commit.   -s  --signoff

Add a Signed-off-by trailer at the end of the commit message. See the signoff option in [git-commit[1] ](/docs/git-commit) for more information.  -S[<keyid>]  --gpg-sign[=<keyid>]  --no-gpg-sign

GPG-sign commits. The keyid argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. --no-gpg-sign is useful to countermand both commit.gpgSign configuration variable, and earlier --gpg-sign.  --ff

If the current HEAD is the same as the parent of the cherry-pick’ed commit, then a fast forward to this commit will be performed.  --allow-empty

## OPTIONS (cont. 2)

By default, cherry-picking an empty commit will fail, indicating that an explicit invocation of git commit --allow-empty is required. This option overrides that behavior, allowing empty commits to be preserved automatically in a cherry-pick. Note that when "--ff" is in effect, empty commits that meet the "fast-forward" requirement will be kept even without this option. Note also, that use of this option only keeps commits that were initially empty (i.e. the commit recorded the same tree as its parent). Commits which are made empty due to a previous commit will cause the cherry-pick to fail. To force the inclusion of those commits, use --empty=keep.  --allow-empty-message

By default, cherry-picking a commit with an empty message will fail. This option overrides that behavior, allowing commits with empty messages to be cherry picked.  --empty=(drop|keep|stop)

How to handle commits being cherry-picked that are redundant with changes already in the current history.

  drop

The commit will be dropped.  keep

The commit will be kept. Implies --allow-empty.  stop

The cherry-pick will stop when the commit is applied, allowing you to examine the commit. This is the default behavior.

Note that --empty=drop and --empty=stop only specify how to handle a commit that was not initially empty, but rather became empty due to a previous commit. Commits that were initially empty will still cause the cherry-pick to fail unless one of --empty=keep or --allow-empty are specified.   --keep-redundant-commits

Deprecated synonym for --empty=keep.  --strategy=<strategy>

Use the given merge strategy. Should only be used once. See the MERGE STRATEGIES section in [git-merge[1] ](/docs/git-merge) for details.  -X<option>  --strategy-option=<option>

Pass the merge strategy-specific option through to the merge strategy. See [git-merge[1] ](/docs/git-merge) for details.  --rerere-autoupdate  --no-rerere-autoupdate

## OPTIONS (cont. 3)

After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. --no-rerere-autoupdate is a good way to double-check what [git-rerere[1] ](/docs/git-rerere) did and catch potential mismerges, before committing the result to the index with a separate [git-add[1] ](/docs/git-add).
