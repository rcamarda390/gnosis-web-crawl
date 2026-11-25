---
title: "git git-push: OPTIONS (cont. 2)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-push
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-push: OPTIONS (cont. 2)."
relates_to:
  - by-subject/git/general/git-git-push.md
  - by-subject/git/general/git-git-push-2.md
  - by-subject/git/general/git-git-push-4.md
---

# git git-push

> Source: https://git-scm.com/docs/git-push · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-push: OPTIONS (cont. 2).

## OPTIONS (cont. 2)

Remove remote branches that don’t have a local counterpart. For example a remote branch tmp will be removed if a local branch with the same name doesn’t exist any more. This also respects refspecs, e.g. git push --prune remote refs/heads/*:refs/tmp/* would make sure that remote refs/tmp/foo will be removed if refs/heads/foo doesn’t exist.  --mirror

Instead of naming each ref to push, specifies that all refs under refs/ (which includes but is not limited to refs/heads/, refs/remotes/, and refs/tags/) be mirrored to the remote repository. Newly created local refs will be pushed to the remote end, locally updated refs will be force updated on the remote end, and deleted refs will be removed from the remote end. This is the default if the configuration option remote.<remote>.mirror is set.  -n  --dry-run

Do everything except actually send the updates.  --porcelain

Produce machine-readable output. The output status line for each ref will be tab-separated and sent to stdout instead of stderr. The full symbolic names of the refs will be given.  -d  --delete

All listed refs are deleted from the remote repository. This is the same as prefixing all refs with a colon.  --tags

All refs under refs/tags are pushed, in addition to refspecs explicitly listed on the command line.  --follow-tags

Push all the refs that would be pushed without this option, and also push annotated tags in refs/tags that are missing from the remote but are pointing at commit-ish that are reachable from the refs being pushed. This can also be specified with configuration variable push.followTags. For more information, see push.followTags in [git-config[1] ](/docs/git-config).  --signed  --no-signed  --signed=(true|false|if-asked)

GPG-sign the push request to update refs on the receiving side, to allow it to be checked by the hooks and/or be logged. Possible values are:

  false  --no-signed

no signing will be attempted.  true  --signed

## OPTIONS (cont. 3)

the push will fail if the server does not support signed pushes.  if-asked

sign if and only if the server supports signed pushes. The push will also fail if the actual call to gpg --sign fails. See [git-receive-pack[1] ](/docs/git-receive-pack) for the details on the receiving end.     --atomic  --no-atomic

Use an atomic transaction on the remote side if available. Either all refs are updated, or on error, no refs are updated. If the server does not support atomic pushes the push will fail.  -o <option>  --push-option=<option>

Transmit the given string to the server, which passes them to the pre-receive as well as the post-receive hook. The given string must not contain a NUL or LF character. When multiple --push-option=<option> are given, they are all sent to the other side in the order listed on the command line. When no --push-option=<option> is given from the command line, the values of configuration variable push.pushOption are used instead.  --receive-pack=<git-receive-pack>  --exec=<git-receive-pack>

Path to the git-receive-pack program on the remote end. Sometimes useful when pushing to a remote repository over ssh, and you do not have the program in a directory on the default $PATH.  --force-with-lease  --no-force-with-lease  --force-with-lease=<refname>  --force-with-lease=<refname>:<expect>

Usually, git push refuses to update a remote ref that is not an ancestor of the local ref used to overwrite it.

This option overrides this restriction if the current value of the remote ref is the expected value. git push fails otherwise.

Imagine that you have to rebase what you have already published. You will have to bypass the "must fast-forward" rule in order to replace the history you originally published with the rebased history. If somebody else built on top of your original history while you are rebasing, the tip of the branch at the remote may advance with their commit, and blindly pushing with --force will lose their work.
