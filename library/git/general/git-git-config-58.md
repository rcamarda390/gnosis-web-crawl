---
title: "git git-config: Variables (cont. 92)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 92)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-57.md
  - by-subject/git/general/git-git-config-59.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 92).

## Variables (cont. 92)

Specifies the number of threads to spawn when loading the index. This is meant to reduce index load time on multiprocessor machines. Specifying 0 or true will cause Git to auto-detect the number of CPUs and set the number of threads accordingly. Specifying 1 or false will disable multithreading. Defaults to true.  index.version

Specify the version with which new index files should be initialized. This does not affect existing repositories. If feature.manyFiles is enabled, then the default is 4.  index.skipHash

When enabled, do not compute the trailing hash for the index file. This accelerates Git commands that manipulate the index, such as git add, git commit, or git status. Instead of storing the checksum, write a trailing set of bytes with value zero, indicating that the computation was skipped.

If you enable index.skipHash, then Git clients older than 2.13.0 will refuse to parse the index and Git clients older than 2.40.0 will report an error during git fsck.

  init.templateDir

Specify the directory from which templates will be copied. (See the "TEMPLATE DIRECTORY" section of [git-init[1] ](/docs/git-init).)  init.defaultBranch

Allows overriding the default branch name e.g. when initializing a new repository.  init.defaultObjectFormat

Allows overriding the default object format for new repositories. See --object-format= in [git-init[1] ](/docs/git-init). Both the command line option and the GIT_DEFAULT_HASH environment variable take precedence over this config.  init.defaultRefFormat

Allows overriding the default ref storage format for new repositories. See --ref-format= in [git-init[1] ](/docs/git-init). Both the command line option and the GIT_DEFAULT_REF_FORMAT environment variable take precedence over this config.  init.defaultSubmodulePathConfig

## Variables (cont. 93)

A boolean that specifies if git init and git clone should automatically set extensions.submodulePathConfig to true. This allows all new repositories to automatically use the submodule path extension. Defaults to false when unset.  instaweb.browser

Specify the program that will be used to browse your working repository in gitweb. See [git-instaweb[1] ](/docs/git-instaweb).  instaweb.httpd

The HTTP daemon command-line to start gitweb on your working repository. See [git-instaweb[1] ](/docs/git-instaweb).  instaweb.local

If true the web server started by [git-instaweb[1] ](/docs/git-instaweb) will be bound to the local IP (127.0.0.1).  instaweb.modulePath

The default module path for [git-instaweb[1] ](/docs/git-instaweb) to use instead of /usr/lib/apache2/modules. Only used if httpd is Apache.  instaweb.port

The port number to bind the gitweb httpd to. See [git-instaweb[1] ](/docs/git-instaweb).  interactive.singleKey

When set to true, allow the user to provide one-letter input with a single key (i.e., without hitting the Enter key) in interactive commands. This is currently used by the --patch mode of [git-add[1] ](/docs/git-add), [git-checkout[1] ](/docs/git-checkout), [git-restore[1] ](/docs/git-restore), [git-commit[1] ](/docs/git-commit), [git-reset[1] ](/docs/git-reset), and [git-stash[1] ](/docs/git-stash).  interactive.diffFilter

When an interactive command (such as git add --patch) shows a colorized diff, git will pipe the diff through the shell command defined by this configuration variable. The command may mark up the diff further for human consumption, provided that it retains a one-to-one correspondence with the lines in the original diff. Defaults to disabled (no filtering).  log.abbrevCommit

If true, make [git-log[1] ](/docs/git-log), [git-show[1] ](/docs/git-show), and [git-whatchanged[1] ](/docs/git-whatchanged) assume --abbrev-commit. You may override this option with --no-abbrev-commit.  log.date
