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
  - by-subject/git/general/git-giteveryday-2.md
  - by-subject/git/general/git-giteveryday-4.md
---

# git giteveryday

> Source: https://git-scm.com/docs/giteveryday · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git giteveryday: Examples.

## Examples

  A typical integrator’s Git day.

```
$ git status (1)
$ git branch --no-merged master (2)
$ mailx (3)
& s 2 3 4 5 ./+to-apply
& s 7 8 ./+hold-linus
& q
$ git switch -c topic/one master
$ git am -3 -i -s ./+to-apply (4)
$ compile/test
$ git switch -c hold/linus && git am -3 -i -s ./+hold-linus (5)
$ git switch topic/one && git rebase master (6)
$ git switch -C seen next (7)
$ git merge topic/one topic/two && git merge hold/linus (8)
$ git switch maint
$ git cherry-pick master~4 (9)
$ compile/test
$ git tag -s -m "GIT 0.99.9x" v0.99.9x (10)
$ git fetch ko && for branch in master maint next seen (11)
    do
	git show-branch ko/$branch $branch (12)
    done
$ git push --follow-tags ko (13)
```

1.

see what you were in the middle of doing, if anything.
1.

see which branches haven’t been merged into master yet. Likewise for any other integration branches e.g. maint, next and seen.
1.

read mails, save ones that are applicable, and save others that are not quite ready (other mail readers are available).
1.

apply them, interactively, with your sign-offs.
1.

create topic branch as needed and apply, again with sign-offs.
1.

rebase internal topic branch that has not been merged to the master or exposed as a part of a stable branch.
1.

restart seen every time from the next.
1.

and bundle topic branches still cooking.
1.

backport a critical fix.
1.

create a signed tag.
1.

make sure master was not accidentally rewound beyond that already pushed out.
1.

In the output from git show-branch, master should have everything ko/master has, and next should have everything ko/next has, etc.
1.

push out the bleeding edge, together with new tags that point into the pushed history.

In this example, the ko shorthand points at the Git maintainer’s repository at kernel.org, and looks like this:

## Examples (cont. 1)

```
(in .git/config)
[remote "ko"]
	url = kernel.org:/pub/scm/git/git.git
	fetch = refs/heads/*:refs/remotes/ko/*
	push = refs/heads/master
	push = refs/heads/next
	push = +refs/heads/seen
	push = refs/heads/maint
```

## Repository Administration

A repository administrator uses the following tools to set up and maintain access to the repository by developers.

-

[git-daemon[1] ](/docs/git-daemon) to allow anonymous download from repository.
-

[git-shell[1] ](/docs/git-shell) can be used as a restricted login shell for shared central repository users.
-

[git-http-backend[1] ](/docs/git-http-backend) provides a server side implementation of Git-over-HTTP ("Smart http") allowing both fetch and push services.
-

[gitweb[1] ](/docs/gitweb) provides a web front-end to Git repositories, which can be set-up using the [git-instaweb[1] ](/docs/git-instaweb) script.

[update hook howto](https://git-scm.com/docs/howto/update-hook-example) has a good example of managing a shared central repository.

In addition there are a number of other widely deployed hosting, browsing and reviewing solutions such as:

-

gitolite, gerrit code review, cgit and others.
