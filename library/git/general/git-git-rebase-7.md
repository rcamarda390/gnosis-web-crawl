---
title: "git git-rebase: OPTIONS (cont. 8)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-rebase
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-rebase: OPTIONS (cont. 8)."
relates_to:
  - by-subject/git/general/git-git-rebase.md
  - by-subject/git/general/git-git-rebase-6.md
  - by-subject/git/general/git-git-rebase-8.md
---

# git git-rebase

> Source: https://git-scm.com/docs/git-rebase · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-rebase: OPTIONS (cont. 8).

## OPTIONS (cont. 8)

Automatically create a temporary stash entry before the operation begins, and apply it after the operation ends. This means that you can run rebase on a dirty worktree. However, use with care: the final stash application after a successful rebase might result in non-trivial conflicts.  --reschedule-failed-exec  --no-reschedule-failed-exec

Automatically reschedule exec commands that failed. This only makes sense in interactive mode (or when an --exec option was provided).

This option applies once a rebase is started. It is preserved for the whole rebase based on, in order, the command line option provided to the initial git rebase, the rebase.rescheduleFailedExec configuration (see [git-config[1] ](/docs/git-config) or "CONFIGURATION" below), or it defaults to false.

Recording this option for the whole rebase is a convenience feature. Otherwise an explicit --no-reschedule-failed-exec at the start would be overridden by the presence of a rebase.rescheduleFailedExec=true configuration when git rebase --continue is invoked. Currently, you cannot pass --[no-]reschedule-failed-exec to git rebase --continue.   --update-refs  --no-update-refs

Automatically force-update any branches that point to commits that are being rebased. Any branches that are checked out in a worktree are not updated in this way.

If the configuration variable rebase.updateRefs is set, then this option can be used to override and disable this setting.

See also INCOMPATIBLE OPTIONS below.

## INCOMPATIBLE OPTIONS

The following options:

-

--apply
-

--whitespace
-

-C

are incompatible with the following options:

-

--merge
-

--strategy
-

--strategy-option
-

--autosquash
-

--rebase-merges
-

--interactive
-

--exec
-

--no-keep-empty
-

--empty=
-

--[no-]reapply-cherry-picks when used without --keep-base
-

--update-refs
-

--root when used without --onto
-

--trailer

In addition, the following pairs of options are incompatible:

-

--keep-base and --onto
-

--keep-base and --root
-

--fork-point and --root

## BEHAVIORAL DIFFERENCES

git rebase has two primary backends: apply and merge. (The apply backend used to be known as the am backend, but the name led to confusion as it looks like a verb instead of a noun. Also, the merge backend used to be known as the interactive backend, but it is now used for non-interactive cases as well. Both were renamed based on lower-level functionality that underpinned each.) There are some subtle differences in how these two backends behave:

## Empty commits

The apply backend unfortunately drops intentionally empty commits, i.e. commits that started empty, though these are rare in practice. It also drops commits that become empty and has no option for controlling this behavior.

The merge backend keeps intentionally empty commits by default (though with -i they are marked as empty in the todo list editor, or they can be dropped automatically with --no-keep-empty).

Similar to the apply backend, by default the merge backend drops commits that become empty unless -i/--interactive is specified (in which case it stops and asks the user what to do). The merge backend also has an --empty=(drop|keep|stop) option for changing the behavior of handling commits that become empty.

## Directory rename detection

Due to the lack of accurate tree information (arising from constructing fake ancestors with the limited information available in patches), directory rename detection is disabled in the apply backend. Disabled directory rename detection means that if one side of history renames a directory and the other adds new files to the old directory, then the new files will be left behind in the old directory without any warning at the time of rebasing that you may want to move these files into the new directory.

Directory rename detection works with the merge backend to provide you warnings in such cases.
