---
title: "git giteveryday"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/giteveryday
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git giteveryday."
relates_to:
  - by-subject/git/general/git-giteveryday-2.md
---

# git giteveryday

> Source: https://git-scm.com/docs/giteveryday · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git giteveryday.

## NAME

giteveryday - A useful minimum set of commands for Everyday Git

## SYNOPSIS

Everyday Git With 20 Commands Or So

## DESCRIPTION

Git users can broadly be grouped into four categories for the purposes of describing here a small set of useful commands for everyday Git.

-

Individual Developer (Standalone) commands are essential for anybody who makes a commit, even for somebody who works alone.
-

If you work with other people, you will need commands listed in the Individual Developer (Participant) section as well.
-

People who play the Integrator role need to learn some more commands in addition to the above.
-

Repository Administration commands are for system administrators who are responsible for the care and feeding of Git repositories.

## Individual Developer (Standalone)

A standalone individual developer does not exchange patches with other people, and works alone in a single repository, using the following commands.

-

[git-init[1] ](/docs/git-init) to create a new repository.
-

[git-log[1] ](/docs/git-log) to see what happened.
-

[git-switch[1] ](/docs/git-switch) and [git-branch[1] ](/docs/git-branch) to switch branches.
-

[git-add[1] ](/docs/git-add) to manage the index file.
-

[git-diff[1] ](/docs/git-diff) and [git-status[1] ](/docs/git-status) to see what you are in the middle of doing.
-

[git-commit[1] ](/docs/git-commit) to advance the current branch.
-

[git-restore[1] ](/docs/git-restore) to undo changes.
-

[git-merge[1] ](/docs/git-merge) to merge between local branches.
-

[git-rebase[1] ](/docs/git-rebase) to maintain topic branches.
-

[git-tag[1] ](/docs/git-tag) to mark a known point.

## Examples

  Use a tarball as a starting point for a new repository.

```
$ tar zxf frotz.tar.gz
$ cd frotz
$ git init
$ git add . (1)
$ git commit -m "import of frotz source tree."
$ git tag v2.43 (2)
```

1.

add everything under the current directory.
1.

make a lightweight, unannotated tag.     Create a topic branch and develop.

```
$ git switch -c alsa-audio (1)
$ edit/compile/test
$ git restore curses/ux_audio_oss.c (2)
$ git add curses/ux_audio_alsa.c (3)
$ edit/compile/test
$ git diff HEAD (4)
$ git commit -a -s (5)
$ edit/compile/test
$ git diff HEAD^ (6)
$ git commit -a --amend (7)
$ git switch master (8)
$ git merge alsa-audio (9)
$ git log --since='3 days ago' (10)
$ git log v2.43.. curses/ (11)
```

1.

create a new topic branch.
1.

revert your botched changes in curses/ux_audio_oss.c.
1.

you need to tell Git if you added a new file; removal and modification will be caught if you do git commit -a later.
1.

to see what changes you are committing.
1.

commit everything, as you have tested, with your sign-off.
1.

look at all your changes including the previous commit.
1.

amend the previous commit, adding all your new changes, using your original message.
1.

switch to the master branch.
1.

merge a topic branch into your master branch.
1.

review commit logs; other forms to limit output can be combined and include -10 (to show up to 10 commits), --until=2005-12-10, etc.
1.

view only the changes that touch what’s in curses/ directory, since v2.43 tag.

## Individual Developer (Participant)

A developer working as a participant in a group project needs to learn how to communicate with others, and uses these commands in addition to the ones needed by a standalone developer.

-

[git-clone[1] ](/docs/git-clone) from the upstream to prime your local repository.
-

[git-pull[1] ](/docs/git-pull) and [git-fetch[1] ](/docs/git-fetch) from "origin" to keep up-to-date with the upstream.
-

[git-push[1] ](/docs/git-push) to shared repository, if you adopt CVS style shared repository workflow.
-

[git-format-patch[1] ](/docs/git-format-patch) to prepare e-mail submission, if you adopt Linux kernel-style public forum workflow.
-

[git-send-email[1] ](/docs/git-send-email) to send your e-mail submission without corruption by your MUA.
-

[git-request-pull[1] ](/docs/git-request-pull) to create a summary of changes for your upstream to pull.
