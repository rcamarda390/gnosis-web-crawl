---
title: "git git-push: REMOTE GROUPS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-push
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-push: REMOTE GROUPS."
relates_to:
  - by-subject/git/general/git-git-push.md
  - by-subject/git/general/git-git-push-7.md
  - by-subject/git/general/git-git-push-9.md
---

# git git-push

> Source: https://git-scm.com/docs/git-push · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-push: REMOTE GROUPS.

## REMOTE GROUPS

A remote group is a named list of remotes configured via remotes.<name> in your git config:

```
$ git config remotes.all-remotes "r1 r2 r3"
```

When a group name is given as the <repository> argument, the push is performed to each member remote in turn. The defining principle is:

```
git push <options> all-remotes <args>
```

is exactly equivalent to:

```
git push <options> r1 <args>
git push <options> r2 <args>
...
git push <options> rN <args>
```

where r1, r2, …​, rN are the members of all-remotes. No special behaviour is added or removed — the group is purely a shorthand for running the same push command against each member remote individually.

When pushing to a group of more than one remote, Git spawns a separate git push subprocess for each member remote in sequence. Each subprocess receives the same flags and refspecs as the original invocation. This means that per-remote push mappings configured via remote.<name>.push and mirror mode (remote.<name>.mirror) are evaluated independently for each remote, and a mirror remote in the group cannot affect the push behaviour of other non-mirror remotes in the same group.

The --atomic option is not supported for group pushes, because atomicity can only be guaranteed within a single transport connection to a single remote. Git will refuse the invocation with an error if --atomic is combined with a group name.

If any member remote fails whether due to a push rejection (e.g. a non-fast-forward update, a server-side hook refusing a ref) or a connection error (e.g. the repository does not exist, authentication fails, or the network is unreachable), Git reports the error and continues pushing to the remaining remotes in the group. The overall exit code is non-zero if any member push fails.

## REMOTE GROUPS (cont. 1)

This means the user is responsible for ensuring that the sequence of individual pushes makes sense. If git push r1 would fail for a given set of options and arguments, then git push all-remotes will fail in the same way when it reaches r1. The group push does not do anything special to make a failing individual push succeed.

## OUTPUT

The output of "git push" depends on the transport method used; this section describes the output when pushing over the Git protocol (either locally or via ssh).

The status of the push is output in tabular form, with each line representing the status of a single ref. Each line is of the form:

```
 <flag> <summary> <from> -> <to> (<reason>)
```

If --porcelain is used, then each line of the output is of the form:

```
 <flag> \t <from>:<to> \t <summary> (<reason>)
```

The status of up-to-date refs is shown only if --porcelain or --verbose option is used.

  <flag>

A single character indicating the status of the ref:

  (space)

for a successfully pushed fast-forward;  +

for a successful forced update;  -

for a successfully deleted ref;  *

for a successfully pushed new ref;  !

for a ref that was rejected or failed to push; and  =

for a ref that was up to date and did not need pushing.     <summary>

For a successfully pushed ref, the summary shows the old and new values of the ref in a form suitable for using as an argument to git log (this is <old>..<new> in most cases, and <old>...<new> for forced non-fast-forward updates).

For a failed update, more details are given:

  rejected

Git did not try to send the ref at all, typically because it is not a fast-forward and you did not force the update.  remote rejected

The remote end refused the update. Usually caused by a hook on the remote side, or because the remote repository has one of the following safety options in effect: receive.denyCurrentBranch (for pushes to the checked out branch), receive.denyNonFastForwards (for forced non-fast-forward updates), receive.denyDeletes or receive.denyDeleteCurrent. See [git-config[1] ](/docs/git-config).  remote failure

The remote end did not report the successful update of the ref, perhaps because of a temporary error on the remote side, a break in the network connection, or other transient error.       from
