---
title: "git git-blame: INCREMENTAL OUTPUT"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-blame
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-blame: INCREMENTAL OUTPUT."
relates_to:
  - by-subject/git/general/git-git-blame.md
  - by-subject/git/general/git-git-blame-4.md
---

# git git-blame

> Source: https://git-scm.com/docs/git-blame · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-blame: INCREMENTAL OUTPUT.

## INCREMENTAL OUTPUT

When called with --incremental option, the command outputs the result as it is built. The output generally will talk about lines touched by more recent commits first (i.e. the lines will be annotated out of order) and is meant to be used by interactive viewers.

The output format is similar to the Porcelain format, but it does not contain the actual lines from the file that is being annotated.

1.

Each blame entry always starts with a line of:

```
<40-byte-hex-sha1> <sourceline> <resultline> <num-lines>
```

Line numbers count from 1.
1.

The first time that a commit shows up in the stream, it has various other information about it printed out with a one-word tag at the beginning of each line describing the extra commit information (author, email, committer, dates, summary, etc.).
1.

Unlike the Porcelain format, the filename information is always given and terminates the entry:

```
filename <whitespace-quoted-filename-goes-here>
```

and thus it is really quite easy to parse for some line- and word-oriented parser (which should be quite natural for most scripting languages).

|    Note  |   For people who do parsing: to make it more robust, just ignore any lines between the first and last one (<40-byte-hex-sha1> and filename lines) where you do not recognize the tag words (or care about that particular one) at the beginning of the "extended information" lines. That way, if there is ever added information (like the commit encoding or extended commit commentary), a blame viewer will not care.  |

## MAPPING AUTHORS

See [gitmailmap[5] ](/docs/gitmailmap).

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  blame.blankBoundary

Show blank commit object name for boundary commits in [git-blame[1] ](/docs/git-blame). This option defaults to false.  blame.coloring

This determines the coloring scheme to be applied to blame output. It can be repeatedLines, highlightRecent, or none which is the default.  blame.date

Specifies the format used to output dates in [git-blame[1] ](/docs/git-blame). If unset the iso format is used. For supported values, see the discussion of the --date option at [git-log[1] ](/docs/git-log).  blame.showEmail

Show the author email instead of author name in [git-blame[1] ](/docs/git-blame). This option defaults to false.  blame.showRoot

Do not treat root commits as boundaries in [git-blame[1] ](/docs/git-blame). This option defaults to false.  blame.ignoreRevsFile

Ignore revisions listed in the file, one unabbreviated object name per line, in [git-blame[1] ](/docs/git-blame). Whitespace and comments beginning with # are ignored. This option may be repeated multiple times. Empty file names will reset the list of ignored revisions. This option will be handled before the command line option --ignore-revs-file.  blame.markUnblamableLines

Mark lines that were changed by an ignored revision that we could not attribute to another commit with a * in the output of [git-blame[1] ](/docs/git-blame).  blame.markIgnoredLines

Mark lines that were changed by an ignored revision that we attributed to another commit with a ? in the output of [git-blame[1] ](/docs/git-blame).

## SEE ALSO

[git-annotate[1] ](/docs/git-annotate)

## GIT

Part of the [git[1] ](/docs/git) suite

### blame
