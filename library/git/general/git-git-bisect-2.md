---
title: "git git-bisect: Alternate terms"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-bisect
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-bisect: Alternate terms."
relates_to:
  - by-subject/git/general/git-git-bisect.md
  - by-subject/git/general/git-git-bisect-3.md
---

# git git-bisect

> Source: https://git-scm.com/docs/git-bisect · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-bisect: Alternate terms.

## Alternate terms

Sometimes you are not looking for the commit that introduced a breakage, but rather for a commit that caused a change between some other "old" state and "new" state. For example, you might be looking for the commit that introduced a particular fix. Or you might be looking for the first commit in which the source-code filenames were finally all converted to your company’s naming standard. Or whatever.

In such cases it can be very confusing to use the terms "good" and "bad" to refer to "the state before the change" and "the state after the change". So instead, you can use the terms "old" and "new", respectively, in place of "good" and "bad". (But note that you cannot mix "good" and "bad" with "old" and "new" in a single session.)

In this more general usage, you provide git bisect with a "new" commit that has some property and an "old" commit that doesn’t have that property. Each time git bisect checks out a commit, you test if that commit has the property. If it does, mark the commit as "new"; otherwise, mark it as "old". When the bisection is done, git bisect will report which commit introduced the property.

To use "old" and "new" instead of "good" and bad, you must run git bisect start without commits as argument and then run the following commands to add the commits:

```
git bisect old [<rev>]
```

to indicate that a commit was before the sought change, or

```
git bisect new [<rev>…​]
```

to indicate that it was after.

To get a reminder of the currently used terms, use

```
git bisect terms
```

You can get just the old term with git bisect terms --term-old or git bisect terms --term-good; git bisect terms --term-new and git bisect terms --term-bad can be used to learn how to call the commits more recent than the sought change.

If you would like to use your own terms instead of "bad"/"good" or "new"/"old", you can choose any names you like (except existing bisect subcommands like reset, start, …​) by starting the bisection using

## Alternate terms (cont. 1)

```
git bisect start --term-old <term-old> --term-new <term-new>
```

For example, if you are looking for a commit that introduced a performance regression, you might use

```
$ git bisect start --term-old fast --term-new slow
```

Or if you are looking for the commit that fixed a bug, you might use

```
$ git bisect start --term-new fixed --term-old broken
```

Then, use git bisect <term-old> and git bisect <term-new> instead of git bisect good and git bisect bad to mark commits.

## Bisect visualize/view

To see the currently remaining suspects in gitk, issue the following command during the bisection process (the subcommand view can be used as an alternative to visualize):

```
$ git bisect visualize
```

Git detects a graphical environment through various environment variables:

  DISPLAY

which is set in X Window System environments on Unix systems.  SESSIONNAME

which is set under Cygwin in interactive desktop sessions.  MSYSTEM

which is set under Msys2 and Git for Windows.  SECURITYSESSIONID

which may be set on macOS in interactive desktop sessions.

If none of these environment variables is set, git log is used instead. You can also give command-line options such as -p and --stat.

```
$ git bisect visualize --stat
```

## Bisect log and bisect replay

After having marked revisions as good or bad, issue the following command to show what has been done so far:

```
$ git bisect log
```

If you discover that you made a mistake in specifying the status of a revision, you can save the output of this command to a file, edit it to remove the incorrect entries, and then issue the following commands to return to a corrected state:

```
$ git bisect reset
$ git bisect replay that-file
```
