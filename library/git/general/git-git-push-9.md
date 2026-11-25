---
title: "git git-push: OUTPUT (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-push
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-push: OUTPUT (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-push.md
  - by-subject/git/general/git-git-push-8.md
  - by-subject/git/general/git-git-push-10.md
---

# git git-push

> Source: https://git-scm.com/docs/git-push · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-push: OUTPUT (cont. 1).

## OUTPUT (cont. 1)

The name of the local ref being pushed, minus its refs/<type>/ prefix. In the case of deletion, the name of the local ref is omitted.  to

The name of the remote ref being updated, minus its refs/<type>/ prefix.  reason

A human-readable explanation. In the case of successfully pushed refs, no explanation is needed. For a failed ref, the reason for failure is described.

## PUSH RULES

As a safety feature, the git push command only allows certain kinds of updates to prevent you from accidentally losing data on the remote.

Because branches and tags are intended to be used differently, the safety rules for pushing to a branch are different from the rules for pushing to a tag. In the following rules "update" means any modifications except deletions and creations. Deletions and creations are always allowed, except when forbidden by configuration or hooks.

1.

If the push destination is a branch (refs/heads/*): only fast-forward updates are allowed, which means the destination must be an ancestor of the source commit. The source must be a commit.
1.

If the push destination is a tag (refs/tags/*): all updates will be rejected. The source can be any object.
1.

If the push destination is not a branch or tag:

  -

If the source is a tree or blob object, any updates will be rejected
  -

If the source is a tag or commit object, any fast-forward update is allowed, even in cases where what’s being fast-forwarded is not a commit, but a tag object which happens to point to a new commit which is a fast-forward of the commit the last tag (or commit) it’s replacing. Replacing a tag with an entirely different tag is also allowed, if it points to the same commit, as well as pushing a peeled tag, i.e. pushing the commit that existing tag object points to, or a new tag object which an existing commit points to.

You can override these rules by passing --force or by adding the optional leading + to a refspec. The only exceptions are that no amount of forcing will make a branch accept a non-commit object, and forcing won’t make the remote repository accept a push that it’s configured to deny.

Hooks and configuration can also override or amend these rules, see e.g. receive.denyNonFastForwards and receive.denyDeletes in [git-config[1] ](/docs/git-config) and pre-receive and update in [githooks[5] ](/docs/githooks).
