---
title: "git git-stash: EXAMPLES (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-stash
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-stash: EXAMPLES (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-stash.md
  - by-subject/git/general/git-git-stash-4.md
---

# git git-stash

> Source: https://git-scm.com/docs/git-stash · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-stash: EXAMPLES (cont. 1).

## EXAMPLES (cont. 1)

```
# ... hack hack hack ...
$ git add --patch foo            # add just first part to the index
$ git stash push --keep-index    # save all other changes to the stash
$ edit/build/test first part
$ git commit -m 'First part'     # commit fully tested change
$ git stash pop                  # prepare to work on all other changes
# ... repeat above five steps until one commit remains ...
$ edit/build/test remaining parts
$ git commit foo -m 'Remaining parts'
```

    Saving unrelated changes for future use

When you are in the middle of massive changes and you find some unrelated issue that you don’t want to forget to fix, you can do the change(s), stage them, and use git stash push --staged to stash them out for future use. This is similar to committing the staged changes, only the commit ends-up being in the stash and not on the current branch.

```
# ... hack hack hack ...
$ git add --patch foo           # add unrelated changes to the index
$ git stash push --staged       # save these changes to the stash
# ... hack hack hack, finish current changes ...
$ git commit -m 'Massive'       # commit fully tested changes
$ git switch fixup-branch       # switch to another branch
$ git stash pop                 # to finish work on the saved changes
```

    Recovering stash entries that were cleared/dropped erroneously

If you mistakenly drop or clear stash entries, they cannot be recovered through the normal safety mechanisms. However, you can try the following incantation to get a list of stash entries that are still in your repository, but not reachable any more:

```
git fsck --unreachable |
grep commit | cut -d\  -f3 |
xargs git log --merges --no-walk --grep=WIP
```

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  stash.index

If this is set to true, git stash apply and git stash pop will behave as if --index was supplied. Defaults to false.  stash.showIncludeUntracked

If this is set to true, the git stash show command will show the untracked files of a stash entry. Defaults to false.   stash.showPatch

If this is set to true, the git stash show command without an option will show the stash entry in patch form. Defaults to false.   stash.showStat

If this is set to true, the git stash show command without an option will show a diffstat of the stash entry. Defaults to true.

## EXIT STATUS

The git stash subcommands exit with status 0 on success. The subcommands that apply a stash entry, i.e. apply, pop and branch, exit with status 1 when applying the stash entry resulted in conflicts, in which case the stash entry is left in place, and with a non-zero status other than 1 when they fail for other reasons.

## SEE ALSO

[git-checkout[1] ](/docs/git-checkout), [git-commit[1] ](/docs/git-commit), [git-reflog[1] ](/docs/git-reflog), [git-reset[1] ](/docs/git-reset), [git-switch[1] ](/docs/git-switch)

## GIT

Part of the [git[1] ](/docs/git) suite

### stash
