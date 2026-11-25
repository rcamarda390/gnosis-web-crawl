---
title: "git git-push: OPTIONS (cont. 6)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-push
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-push: OPTIONS (cont. 6)."
relates_to:
  - by-subject/git/general/git-git-push.md
  - by-subject/git/general/git-git-push-4.md
  - by-subject/git/general/git-git-push-6.md
---

# git git-push

> Source: https://git-scm.com/docs/git-push · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-push: OPTIONS (cont. 6).

## OPTIONS (cont. 6)

Usually, git push will refuse to update a branch that is not an ancestor of the commit being pushed.

This flag disables that check, the other safety checks in PUSH RULES below, and the checks in --force-with-lease. It can cause the remote repository to lose commits; use it with care.

Note that --force applies to all the refs that are pushed, hence using it with push.default set to matching or with multiple push destinations configured with remote.<name>.push may overwrite refs other than the current branch (including local refs that are strictly behind their remote counterpart). To force a push to only one branch, use a + in front of the refspec to push (e.g git push origin +master to force a push to the master branch). See the <refspec>... section above for details.   --force-if-includes  --no-force-if-includes

Force an update only if the tip of the remote-tracking ref has been integrated locally.

This option enables a check that verifies if the tip of the remote-tracking ref is reachable from one of the "reflog" entries of the local branch based in it for a rewrite. The check ensures that any updates from the remote have been incorporated locally by rejecting the forced update if that is not the case.

If the option is passed without specifying --force-with-lease, or specified along with --force-with-lease=<refname>:<expect>, it is a "no-op".

Specifying --no-force-if-includes disables this behavior.   --repo=<repository>

This option is equivalent to the <repository> argument. If both are specified, the command-line argument takes precedence.  -u  --set-upstream

For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less [git-pull[1] ](/docs/git-pull) and other commands. For more information, see branch.<name>.merge in [git-config[1] ](/docs/git-config).  --thin  --no-thin

## OPTIONS (cont. 7)

These options are passed to [git-send-pack[1] ](/docs/git-send-pack). A thin transfer significantly reduces the amount of sent data when the sender and receiver share many of the same objects in common. The default is --thin.  -q  --quiet

Suppress all output, including the listing of updated refs, unless an error occurs. Progress is not reported to the standard error stream.  -v  --verbose

Run verbosely.  --progress

Progress status is reported on the standard error stream by default when it is attached to a terminal, unless -q is specified. This flag forces progress status even if the standard error stream is not directed to a terminal.  --no-recurse-submodules  --recurse-submodules=(check|on-demand|only|no)

May be used to make sure all submodule commits used by the revisions to be pushed are available on a remote-tracking branch. Possible values are:

  check

 Git will verify that all submodule commits that changed in the revisions to be pushed are available on at least one remote of the submodule. If any commits are missing the push will be aborted and exit with non-zero status.  on-demand

all submodules that changed in the revisions to be pushed will be pushed. If on-demand was not able to push all necessary revisions it will also be aborted and exit with non-zero status.  only

all submodules will be pushed while the superproject is left unpushed.  no

override the push.recurseSubmodules configuration variable when no submodule recursion is required. Similar to using --no-recurse-submodules.

When using on-demand or only, if a submodule has a push.recurseSubmodules=(on-demand|only) or submodule.recurse configuration, further recursion will occur. In this case, only is treated as on-demand.   --verify  --no-verify

Toggle the pre-push hook (see [githooks[5] ](/docs/githooks)). The default is --verify, giving the hook a chance to prevent the push. With --no-verify, the hook is bypassed completely.  -4  --ipv4

## OPTIONS (cont. 8)

Use IPv4 addresses only, ignoring IPv6 addresses.  -6  --ipv6

Use IPv6 addresses only, ignoring IPv4 addresses.
