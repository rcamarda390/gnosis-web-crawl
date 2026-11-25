---
title: "git git-status: Porcelain Format Version 2 (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-status
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-status: Porcelain Format Version 2 (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-status.md
  - by-subject/git/general/git-git-status-4.md
  - by-subject/git/general/git-git-status-6.md
---

# git git-status

> Source: https://git-scm.com/docs/git-status · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-status: Porcelain Format Version 2 (cont. 1).

## Porcelain Format Version 2 (cont. 1)

|  Field |  Meaning |
|   <XY> |      A 2 character field containing the staged and unstaged XY values described in the short format, with unchanged indicated by a "." rather than a space.  |
|   <sub> |      A 4 character field describing the submodule state. "N…​" when the entry is not a submodule. S<c><m><u> when the entry is a submodule.
-   <c> is "C" if the commit changed; otherwise ".".
-   <m> is "M" if it has tracked changes; otherwise ".".
-   <u> is "U" if there are untracked changes; otherwise ".".    |
|   <mH> |      The octal file mode in HEAD.  |
|   <mI> |      The octal file mode in the index.  |
|   <mW> |      The octal file mode in the worktree.  |
|   <hH> |      The object name in HEAD.  |
|   <hI> |      The object name in the index.  |
|   <X><score> |      The rename or copy score (denoting the percentage of similarity between the source and target of the move or copy). For example "R100" or "C75".  |
|   <path> |      The pathname. In a renamed/copied entry, this is the target path.  |
|   <sep> |      When the -z option is used, the 2 pathnames are separated with a NUL (ASCII 0x00) byte; otherwise, a TAB (ASCII 0x09) byte separates them.  |
|   <origPath> |      The pathname in the commit at HEAD or in the index. This is only present in a renamed/copied entry, and tells where the renamed/copied contents came from.  |

Unmerged entries have the following format; the first character is a "u" to distinguish from ordinary changed entries.

```
u <XY> <sub> <m1> <m2> <m3> <mW> <h1> <h2> <h3> <path>
```

## Porcelain Format Version 2 (cont. 2)

|  Field |  Meaning |
|   <XY> |      A 2 character field describing the conflict type as described in the short format.  |
|   <sub> |      A 4 character field describing the submodule state as described above.  |
|   <m1> |      The octal file mode in stage 1.  |
|   <m2> |      The octal file mode in stage 2.  |
|   <m3> |      The octal file mode in stage 3.  |
|   <mW> |      The octal file mode in the worktree.  |
|   <h1> |      The object name in stage 1.  |
|   <h2> |      The object name in stage 2.  |
|   <h3> |      The object name in stage 3.  |
|   <path> |      The pathname.  |

#### Other Items

Following the tracked entries (and if requested), a series of lines will be printed for untracked and then ignored items found in the worktree.

Untracked items have the following format:

```
? <path>
```

Ignored items have the following format:

```
! <path>
```

#### Pathname Format Notes and -z

When the -z option is given, pathnames are printed as is and without any quoting and lines are terminated with a NUL (ASCII 0x00) byte.

Without the -z option, pathnames with "unusual" characters are quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)).

## CONFIGURATION

The command honors color.status (or status.color — they mean the same thing and the latter is kept for backward compatibility) and color.status.<slot> configuration variables to colorize its output.

If the config variable status.relativePaths is set to false, then all paths shown are relative to the repository root, not to the current directory.

If status.submoduleSummary is set to a non zero number or true (identical to -1 or an unlimited number), the submodule summary will be enabled for the long format and a summary of commits for modified submodules will be shown (see --summary-limit option of [git-submodule[1] ](/docs/git-submodule)). Please note that the summary output from the status command will be suppressed for all submodules when diff.ignoreSubmodules is set to all or only for those submodules where submodule.<name>.ignore=all. To also view the summary for ignored submodules you can either use the --ignore-submodules=dirty command line option or the git submodule summary command, which shows a similar output but does not honor these settings.
