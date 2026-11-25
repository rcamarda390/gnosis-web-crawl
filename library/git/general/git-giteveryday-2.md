---
title: "git giteveryday: Examples"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/giteveryday
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git giteveryday: Examples."
relates_to:
  - by-subject/git/general/git-giteveryday.md
  - by-subject/git/general/git-giteveryday-3.md
---

# git giteveryday

> Source: https://git-scm.com/docs/giteveryday · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git giteveryday: Examples.

## Examples

  Clone the upstream and work on it. Feed changes to upstream.

```
$ git clone git://git.kernel.org/pub/scm/.../torvalds/linux-2.6 my2.6
$ cd my2.6
$ git switch -c mine master (1)
$ edit/compile/test; git commit -a -s (2)
$ git format-patch master (3)
$ git send-email --to="person <email@example.com>" 00*.patch (4)
$ git switch master (5)
$ git pull (6)
$ git log -p ORIG_HEAD.. arch/i386 include/asm-i386 (7)
$ git ls-remote --heads http://git.kernel.org/.../jgarzik/libata-dev.git (8)
$ git pull git://git.kernel.org/pub/.../jgarzik/libata-dev.git ALL (9)
$ git reset --hard ORIG_HEAD (10)
$ git gc (11)
```

1.

checkout a new branch mine from master.
1.

repeat as needed.
1.

extract patches from your branch, relative to master,
1.

and email them.
1.

return to master, ready to see what’s new
1.

git pull fetches from origin by default and merges into the current branch.
1.

immediately after pulling, look at the changes done upstream since last time we checked, only in the area we are interested in.
1.

check the branch names in an external repository (if not known).
1.

fetch from a specific branch ALL from a specific repository and merge it.
1.

revert the pull.
1.

garbage collect leftover objects from reverted pull.     Push into another repository.

```
satellite$ git clone mothership:frotz frotz (1)
satellite$ cd frotz
satellite$ git config --get-regexp '^(remote|branch)\.' (2)
remote.origin.url mothership:frotz
remote.origin.fetch refs/heads/*:refs/remotes/origin/*
branch.master.remote origin
branch.master.merge refs/heads/master
satellite$ git config remote.origin.push \
	   +refs/heads/*:refs/remotes/satellite/* (3)
satellite$ edit/compile/test/commit
satellite$ git push origin (4)

mothership$ cd frotz
mothership$ git switch master
mothership$ git merge satellite/master (5)
```

1.

mothership machine has a frotz repository under your home directory; clone from it to start a repository on the satellite machine.
1.

## Examples (cont. 1)

clone sets these configuration variables by default. It arranges git pull to fetch and store the branches of mothership machine to local remotes/origin/* remote-tracking branches.
1.

arrange git push to push all local branches to their corresponding branch of the mothership machine.
1.

push will stash all our work away on remotes/satellite/* remote-tracking branches on the mothership machine. You could use this as a back-up method. Likewise, you can pretend that mothership "fetched" from you (useful when access is one sided).
1.

on mothership machine, merge the work done on the satellite machine into the master branch.     Branch off of a specific tag.

```
$ git switch -c private2.6.14 v2.6.14 (1)
$ edit/compile/test; git commit -a
$ git checkout master
$ git cherry-pick v2.6.14..private2.6.14 (2)
```

1.

create a private branch based on a well known (but somewhat behind) tag.
1.

forward port all changes in private2.6.14 branch to master branch without a formal "merging". Or longhand
 git format-patch -k -m --stdout v2.6.14..private2.6.14 | git am -3 -k

An alternate participant submission mechanism is using the git request-pull or pull-request mechanisms (e.g. as used on GitHub (www.github.com) to notify your upstream of your contribution.

## Integrator

A fairly central person acting as the integrator in a group project receives changes made by others, reviews and integrates them and publishes the result for others to use, using these commands in addition to the ones needed by participants.

This section can also be used by those who respond to git request-pull or pull-request on GitHub (www.github.com) to integrate the work of others into their history. A sub-area lieutenant for a repository will act both as a participant and as an integrator.

-

[git-am[1] ](/docs/git-am) to apply patches e-mailed in from your contributors.
-

[git-pull[1] ](/docs/git-pull) to merge from your trusted lieutenants.
-

[git-format-patch[1] ](/docs/git-format-patch) to prepare and send suggested alternative to contributors.
-

[git-revert[1] ](/docs/git-revert) to undo botched commits.
-

[git-push[1] ](/docs/git-push) to publish the bleeding edge.
