---
title: "git git-log: DISCUSSION (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-log
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-log: DISCUSSION (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-log.md
  - by-subject/git/general/git-git-log-29.md
  - by-subject/git/general/git-git-log-31.md
---

# git git-log

> Source: https://git-scm.com/docs/git-log · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-log: DISCUSSION (cont. 1).

## DISCUSSION (cont. 1)

Commit objects created with the above setting record the value of i18n.commitEncoding in their encoding header. This is to help other people who look at them later. Lack of this header implies that the commit log message is encoded in UTF-8.
1.

git log, git show, git blame and friends look at the encoding header of a commit object, and try to re-code the log message into UTF-8 unless otherwise specified. You can specify the desired output encoding with i18n.logOutputEncoding in .git/config file, like this:

```
[i18n]
	logOutputEncoding = ISO-8859-1
```

If you do not have this configuration variable, the value of i18n.commitEncoding is used instead.

Note that we deliberately chose not to re-code the commit log message when a commit is made to force UTF-8 at the commit object level, because re-coding to UTF-8 is not necessarily a reversible operation.

## CONFIGURATION

See [git-config[1] ](/docs/git-config) for core variables and [git-diff[1] ](/docs/git-diff) for settings related to diff generation.

  format.pretty

Default for the --format option. (See Pretty Formats above.) Defaults to medium.  i18n.logOutputEncoding

Encoding to use when displaying logs. (See Discussion above.) Defaults to the value of i18n.commitEncoding if set, and UTF-8 otherwise.

Everything above this line in this section isn’t included from the [git-config[1] ](/docs/git-config) documentation. The content that follows is the same as what’s found there:

  log.abbrevCommit

If true, make [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), and [git-whatchanged[1] ](/docs/git-whatchanged) assume --abbrev-commit. You may override this option with --no-abbrev-commit.  log.date

Set the default date-time mode for the log command. Setting a value for log.date is similar to using git log's --date option. See [git-log[1] ](/docs/git-log) for details.

If the format is set to "auto:foo" and the pager is in use, format "foo" will be used for the date format. Otherwise, "default" will be used.   log.decorate

Print out the ref names of any commits that are shown by the log command. Possible values are:

  short

the ref name prefixes refs/heads/, refs/tags/ and refs/remotes/ are not printed.  full

the full ref name (including prefix) are printed.  auto

if the output is going to a terminal, the ref names are shown as if short were given, otherwise no ref names are shown.

This is the same as the --decorate option of the git log.   log.initialDecorationSet

By default, git log only shows decorations for certain known ref namespaces. If all is specified, then show all refs as decorations.  log.excludeDecoration

Exclude the specified patterns from the log decorations. This is similar to the --decorate-refs-exclude command-line option, but the config option can be overridden by the --decorate-refs option.  log.diffMerges
