---
title: "git git-rebase: OPTIONS (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-rebase
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-rebase: OPTIONS (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-rebase.md
  - by-subject/git/general/git-git-rebase-3.md
  - by-subject/git/general/git-git-rebase-5.md
---

# git git-rebase

> Source: https://git-scm.com/docs/git-rebase · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-rebase: OPTIONS (cont. 2).

## OPTIONS (cont. 2)

Reapply all clean cherry-picks of any upstream commit instead of preemptively dropping them. (If these commits then become empty after rebasing, because they contain a subset of already upstream changes, the behavior towards them is controlled by the --empty flag.)

In the absence of --keep-base (or if --no-reapply-cherry-picks is given), these commits will be automatically dropped. Because this necessitates reading all upstream commits, this can be expensive in repositories with a large number of upstream commits that need to be read. When using the merge backend, warnings will be issued for each dropped commit (unless --quiet is given). Advice will also be issued unless advice.skippedCherryPicks is set to false (see [git-config[1] ](/docs/git-config)).

--reapply-cherry-picks allows rebase to forgo reading all upstream commits, potentially improving performance.

See also INCOMPATIBLE OPTIONS below.   --allow-empty-message

No-op. Rebasing commits with an empty message used to fail and this option would override that behavior, allowing commits with empty messages to be rebased. Now commits with an empty message do not cause rebasing to halt.

See also INCOMPATIBLE OPTIONS below.   -m  --merge

Using merging strategies to rebase (default).

Note that a rebase merge works by replaying each commit from the working branch on top of the <upstream> branch. Because of this, when a merge conflict happens, the side reported as ours is the so-far rebased series, starting with <upstream>, and theirs is the working branch. In other words, the sides are swapped.

See also INCOMPATIBLE OPTIONS below.   -s <strategy>  --strategy=<strategy>

Use the given merge strategy, instead of the default ort. This implies --merge.

Because git rebase replays each commit from the working branch on top of the <upstream> branch using the given strategy, using the ours strategy simply empties all patches from the <branch>, which makes little sense.

## OPTIONS (cont. 3)

See also INCOMPATIBLE OPTIONS below.   -X <strategy-option>  --strategy-option=<strategy-option>

Pass the <strategy-option> through to the merge strategy. This implies --merge and, if no strategy has been specified, -s ort. Note the reversal of ours and theirs as noted above for the -m option.

See also INCOMPATIBLE OPTIONS below.   --rerere-autoupdate  --no-rerere-autoupdate

After the rerere mechanism reuses a recorded resolution on the current conflict to update the files in the working tree, allow it to also update the index with the result of resolution. --no-rerere-autoupdate is a good way to double-check what [git-rerere[1] ](/docs/git-rerere) did and catch potential mismerges, before committing the result to the index with a separate [git-add[1] ](/docs/git-add).  -S[<keyid>]  --gpg-sign[=<keyid>]  --no-gpg-sign

GPG-sign commits. The keyid argument is optional and defaults to the committer identity; if specified, it must be stuck to the option without a space. --no-gpg-sign is useful to countermand both commit.gpgSign configuration variable, and earlier --gpg-sign.  -q  --quiet

Be quiet. Implies --no-stat.  -v  --verbose

Be verbose. Implies --stat.  --stat

Show a diffstat of what changed upstream since the last rebase. The diffstat is also controlled by the configuration option rebase.stat.  -n  --no-stat

Do not show a diffstat as part of the rebase process.  --no-verify

This option bypasses the pre-rebase hook. See also [githooks[5] ](/docs/githooks).  --verify

Allows the pre-rebase hook to run, which is the default. This option can be used to override --no-verify. See also [githooks[5] ](/docs/githooks).  -C<n>

Ensure at least <n> lines of surrounding context match before and after each change. When fewer lines of surrounding context exist they all must match. By default no context is ever ignored. Implies --apply.

See also INCOMPATIBLE OPTIONS below.   --no-ff  --force-rebase  -f
