---
title: "git git-config: Variables (cont. 8)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 8)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-15.md
  - by-subject/git/general/git-git-config-17.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 8).

## Variables (cont. 8)

If all groups are the same size, it is possible that groups containing newer commits will be able to be used less often than earlier groups, since it is more likely that the references pointing at newer commits will be updated more often than a reference pointing at an old commit.   bitmapPseudoMerge.<name>.sampleRate

Determines the proportion of non-bitmapped commits (among reference tips) which are selected for inclusion in an unstable pseudo-merge bitmap. Must be greater than 0 and less than or equal to 1. The default is 1.  bitmapPseudoMerge.<name>.threshold

Determines the minimum age of non-bitmapped commits (among reference tips, as above) which are candidates for inclusion in an unstable pseudo-merge bitmap. The default is 1.week.ago.  bitmapPseudoMerge.<name>.maxMerges

Determines the maximum number of pseudo-merge commits among which commits may be distributed.

For pseudo-merge groups whose pattern does not contain any capture groups, this setting is applied for all commits matching the regular expression. For patterns that have one or more capture groups, this setting is applied for each distinct capture group.

For example, if your capture group is refs/tags/, then this setting will distribute all tags into a maximum of maxMerges pseudo-merge commits. However, if your capture group is, say, refs/remotes/([0-9]+)/tags/, then this setting will be applied to each remote’s set of tags individually.

Must be non-negative. The default value is 64.   bitmapPseudoMerge.<name>.stableThreshold

Determines the minimum age of commits (among reference tips, as above, however stable commits are still considered candidates even when they have been covered by a bitmap) which are candidates for a stable a pseudo-merge bitmap. The default is 1.month.ago.

## Variables (cont. 9)

Setting this threshold to a smaller value (e.g., 1.week.ago) will cause more stable groups to be generated (which impose a one-time generation cost) but those groups will likely become stale over time. Using a larger value incurs the opposite penalty (fewer stable groups which are more useful).   bitmapPseudoMerge.<name>.stableSize

Determines the size (in number of commits) of a stable psuedo-merge bitmap. The default is 512.  blame.blankBoundary

Show blank commit object name for boundary commits in [git-blame[1] ](/docs/git-blame). This option defaults to false.  blame.coloring

This determines the coloring scheme to be applied to blame output. It can be repeatedLines, highlightRecent, or none which is the default.  blame.date

Specifies the format used to output dates in [git-blame[1] ](/docs/git-blame). If unset the iso format is used. For supported values, see the discussion of the --date option at [git-log[1] ](/docs/git-log).  blame.showEmail

Show the author email instead of author name in [git-blame[1] ](/docs/git-blame). This option defaults to false.  blame.showRoot

Do not treat root commits as boundaries in [git-blame[1] ](/docs/git-blame). This option defaults to false.  blame.ignoreRevsFile

Ignore revisions listed in the file, one unabbreviated object name per line, in [git-blame[1] ](/docs/git-blame). Whitespace and comments beginning with # are ignored. This option may be repeated multiple times. Empty file names will reset the list of ignored revisions. This option will be handled before the command line option --ignore-revs-file.  blame.markUnblamableLines

Mark lines that were changed by an ignored revision that we could not attribute to another commit with a * in the output of [git-blame[1] ](/docs/git-blame).  blame.markIgnoredLines

Mark lines that were changed by an ignored revision that we attributed to another commit with a ? in the output of [git-blame[1] ](/docs/git-blame).  branch.autoSetupMerge
