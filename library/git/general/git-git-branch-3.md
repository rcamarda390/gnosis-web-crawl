---
title: "git git-branch: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-branch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-branch: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-branch.md
  - by-subject/git/general/git-git-branch-2.md
  - by-subject/git/general/git-git-branch-4.md
---

# git git-branch

> Source: https://git-scm.com/docs/git-branch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-branch: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

Display branch listing in columns. See configuration variable column.branch for option syntax. --column and --no-column without options are equivalent to always and never respectively.

This option is only applicable in non-verbose mode.   --sort=<key>

Sort based on <key>. Prefix - to sort in descending order of the value. You may use the --sort=<key> option multiple times, in which case the last key becomes the primary key. The keys supported are the same as those in [git-for-each-ref[1] ](/docs/git-for-each-ref). Sort order defaults to the value configured for the branch.sort variable if it exists, or to sorting based on the full refname (including refs/... prefix). This lists detached HEAD (if present) first, then local branches and finally remote-tracking branches. See [git-config[1] ](/docs/git-config).  -r  --remotes

List or delete (if used with -d) the remote-tracking branches. Combine with --list to match the optional pattern(s).  -a  --all

List both remote-tracking branches and local branches. Combine with --list to match optional pattern(s).  -l  --list

List branches. With optional <pattern>..., e.g. git branch --list maint-*', list only the branches that match the pattern(s).  --show-current

Print the name of the current branch. In detached HEAD state, nothing is printed.  --delete-merged <pattern>

Delete local branches whose configured upstream matches <pattern>, but only when their tip is reachable from that upstream. In other words, the work on the branch has already landed on the upstream it tracks, so the local copy is no longer needed. <pattern> may name a ref, a remote (using the branch its HEAD points at), or a shell-style glob. The option can be repeated to widen the upstream match. Optional <branch-pattern> arguments limit which local branches are considered, e.g. git branch --delete-merged origin/*' topic-*'.

A branch is not deleted when:

-

its configured upstream ref no longer exists,
-

it is checked out in any worktree,
-

## OPTIONS (cont. 2)

pushing it to the remote configured by branch.<name>.remote would update its upstream, so it cannot be distinguished from a branch that just looks fully merged right after a pull; this is determined by the remote’s configured push and fetch refspecs,
-

it is the local upstream of a branch that is not being deleted, or
-

branch.<name>.deleteMerged is set to false.

When such a local upstream branch has its own upstream deleted by the same operation, its upstream configuration is cleared.

A branch whose work has not yet been merged into its upstream is silently skipped. Delete it with git branch -D if you want to remove it anyway.   --dry-run

With --delete-merged, print which branches would be deleted and exit without touching any ref. Useful for sanity-checking a wide pattern like origin/*' before committing to the deletion.  -v  -vv  --verbose

When in list mode, show sha1 and commit subject line for each head, along with relationship to upstream branch (if any). If given twice, print the path of the linked worktree (if any) and the name of the upstream branch, as well (see also git remote show <remote>). Note that the current worktree’s HEAD will not have its path printed (it will always be your current directory).  -q  --quiet

Be more quiet when creating or deleting a branch, suppressing non-error messages.  --abbrev=<n>

In the verbose listing that show the commit object name, show the shortest prefix that is at least <n> hexdigits long that uniquely refers the object. The default value is 7 and can be overridden by the core.abbrev config option.  --no-abbrev

Display the full sha1s in the output listing rather than abbreviating them.  -t  --track[=(direct|inherit)]
