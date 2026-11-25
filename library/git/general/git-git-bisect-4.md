---
title: "git git-bisect: Bisect run"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-bisect
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-bisect: Bisect run."
relates_to:
  - by-subject/git/general/git-git-bisect.md
  - by-subject/git/general/git-git-bisect-3.md
  - by-subject/git/general/git-git-bisect-5.md
---

# git git-bisect

> Source: https://git-scm.com/docs/git-bisect · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-bisect: Bisect run.

## Bisect run

If you have a script that can tell if the current source code is good or bad, you can bisect by issuing the command:

```
git bisect run <cmd> [<arg>…​]
```

Note that <cmd> run with <arg> should exit with code 0 if the current source code is good/old, and exit with a code between 1 and 127 (inclusive), except 125, if the current source code is bad/new.

Any other exit code will abort the bisect process. It should be noted that a program that terminates via exit(-1) leaves $? = 255, (see the exit(3) manual page), as the value is chopped with & 0377.

The special exit code 125 should be used when the current source code cannot be tested. If the script exits with this code, the current revision will be skipped (see git bisect skip above). 125 was chosen as the highest sensible value to use for this purpose, because 126 and 127 are used by POSIX shells to signal specific error status (127 is for command not found, 126 is for command found but not executable—​these details do not matter, as they are normal errors in the script, as far as bisect run is concerned).

You may often find that during a bisect session you want to have temporary modifications (e.g. s/#define DEBUG 0/#define DEBUG 1/ in a header file, or "revision that does not have this commit needs this patch applied to work around another problem this bisection is not interested in") applied to the revision being tested.

To cope with such a situation, after the inner git bisect finds the next revision to test, the script can apply the patch before compiling, run the real test, and afterwards decide if the revision (possibly with the needed patch) passed the test and then rewind the tree to the pristine state. Finally the script should exit with the status of the real test to let the git bisect run command loop determine the eventual outcome of the bisect session.

## OPTIONS

  --no-checkout

Do not checkout the new working tree at each iteration of the bisection process. Instead just update the reference named BISECT_HEAD to make it point to the commit that should be tested.

This option may be useful when the test you would perform in each step does not require a checked out tree.

If the repository is bare, --no-checkout is assumed.   --first-parent

Follow only the first parent commit upon seeing a merge commit.

In detecting regressions introduced through the merging of a branch, the merge commit will be identified as introduction of the bug and its ancestors will be ignored.

This option is particularly useful in avoiding false positives when a merged branch contained broken or non-buildable commits, but the merge itself was OK.   --reset-when-found[=<where>]

Once the first bad commit is found, report it and clean up the bisection state. <where> may be original to return to the commit checked out before git bisect start, or found to leave the first bad commit checked out. If <where> is omitted, it defaults to original.

This option may be given to git bisect start or to git bisect run. It cannot be used for a bisection started with --no-checkout.
