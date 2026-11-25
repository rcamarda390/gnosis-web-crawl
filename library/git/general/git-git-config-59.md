---
title: "git git-config: Variables (cont. 94)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 94)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-58.md
  - by-subject/git/general/git-git-config-60.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 94).

## Variables (cont. 94)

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

Set diff format to be used when --diff-merges=on is specified, see --diff-merges in [git-log[1] ](/docs/git-log) for details. Defaults to separate.  log.follow

If true, git log will act as if the --follow option was used when a single <path> is given. This has the same limitations as --follow, i.e. it cannot be used to follow multiple files.  log.graphColors

A list of colors, separated by commas, that can be used to draw history lines in git log --graph.  log.graphIndent

If true, indent visual roots when rendering the graphs with --graph. Set true by default. It can be overriden with --[no-]graph-indent.  log.showRoot

## Variables (cont. 95)

If true, the initial commit will be shown as a big creation event. This is equivalent to a diff against an empty tree. Tools like [git-log[1] ](/docs/git-log) or [git-whatchanged[1] ](/docs/git-whatchanged), which normally hide the root commit will now show it. True by default.  log.showSignature

If true, makes [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), and [git-whatchanged[1] ](/docs/git-whatchanged) assume --show-signature.  log.mailmap

If true, makes [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), and [git-whatchanged[1] ](/docs/git-whatchanged) assume --use-mailmap, otherwise assume --no-use-mailmap. True by default.  lsrefs.unborn

May be "advertise" (the default), "allow", or "ignore". If "advertise", the server will respond to the client sending "unborn" (as described in [gitprotocol-v2[5] ](/docs/gitprotocol-v2)) and will advertise support for this feature during the protocol v2 capability advertisement. "allow" is the same as "advertise" except that the server will not advertise support for this feature; this is useful for load-balanced servers that cannot be updated atomically (for example), since the administrator could configure "allow", then after a delay, configure "advertise".  mailinfo.scissors

If true, makes [git-mailinfo[1] ](/docs/git-mailinfo) (and therefore [git-am[1] ](/docs/git-am)) act by default as if the --scissors option was provided on the command-line. When active, this feature removes everything from the message body before a scissors line (i.e. consisting mainly of ">8", "8<" and "-").  mailmap.file

The location of an augmenting mailmap file. The default mailmap, located in the root of the repository, is loaded first, then the mailmap file pointed to by this variable. The location of the mailmap file may be in a repository subdirectory, or somewhere outside of the repository itself. See [git-shortlog[1] ](/docs/git-shortlog) and [git-blame[1] ](/docs/git-blame).  mailmap.blob
