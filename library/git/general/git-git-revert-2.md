---
title: "git git-revert: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-revert
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-revert: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-revert.md
---

# git git-revert

> Source: https://git-scm.com/docs/git-revert · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-revert: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

This is useful when reverting more than one commits' effect to your index in a row.   -S[<keyid>]  --gpg-sign[=<keyid>]  --no-gpg-sign

GPG-sign commits. The keyid argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. --no-gpg-sign is useful to countermand both commit.gpgSign configuration variable, and earlier --gpg-sign.  -s  --signoff

Add a Signed-off-by trailer at the end of the commit message. See the signoff option in [git-commit[1] ](/docs/git-commit) for more information.  --strategy=<strategy>

Use the given merge strategy. Should only be used once. See the MERGE STRATEGIES section in [git-merge[1] ](/docs/git-merge) for details.  -X<option>  --strategy-option=<option>

Pass the merge strategy-specific option through to the merge strategy. See [git-merge[1] ](/docs/git-merge) for details.  --rerere-autoupdate  --no-rerere-autoupdate

After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. --no-rerere-autoupdate is a good way to double-check what [git-rerere[1] ](/docs/git-rerere) did and catch potential mismerges, before committing the result to the index with a separate [git-add[1] ](/docs/git-add).  --reference

Instead of starting the body of the log message with "This reverts <full-object-name-of-the-commit-being-reverted>.", refer to the commit using "--pretty=reference" format (cf. [git-log[1] ](/docs/git-log)). The revert.reference configuration variable can be used to enable this option by default.

## SEQUENCER SUBCOMMANDS

  --continue

Continue the operation in progress using the information in .git/sequencer. Can be used to continue after resolving conflicts in a failed cherry-pick or revert.  --skip

Skip the current commit and continue with the rest of the sequence.  --quit

Forget about the current operation in progress. Can be used to clear the sequencer state after a failed cherry-pick or revert.  --abort

Cancel the operation and return to the pre-sequence state.

## EXAMPLES

  git revert HEAD~3

Revert the changes specified by the fourth last commit in HEAD and create a new commit with the reverted changes.  git revert -n master~5..master~2

Revert the changes done by commits from the fifth last commit in master (included) to the third last commit in master (included), but do not create any commit with the reverted changes. The revert only modifies the working tree and the index.

## DISCUSSION

While git creates a basic commit message automatically, it is strongly recommended to explain why the original commit is being reverted. In addition, repeatedly reverting reverts will result in increasingly unwieldy subject lines, for example Reapply "Reapply "<original-subject>"". Please consider rewording these to be shorter and more unique.

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  revert.reference

Setting this variable to true makes git revert behave as if the --reference option is given.

## SEE ALSO

[git-cherry-pick[1] ](/docs/git-cherry-pick)

## GIT

Part of the [git[1] ](/docs/git) suite

### revert
