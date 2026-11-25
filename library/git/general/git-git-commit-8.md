---
title: "git git-commit: ENVIRONMENT AND CONFIGURATION VARIABLES"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-commit
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-commit: ENVIRONMENT AND CONFIGURATION VARIABLES."
relates_to:
  - by-subject/git/general/git-git-commit.md
  - by-subject/git/general/git-git-commit-7.md
---

# git git-commit

> Source: https://git-scm.com/docs/git-commit · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-commit: ENVIRONMENT AND CONFIGURATION VARIABLES.

## ENVIRONMENT AND CONFIGURATION VARIABLES

The editor used to edit the commit log message will be chosen from the GIT_EDITOR environment variable, the core.editor configuration variable, the VISUAL environment variable, or the EDITOR environment variable (in that order). See [git-var[1] ](/docs/git-var) for details.

Everything above this line in this section isn’t included from the [git-config[1] ](/docs/git-config) documentation. The content that follows is the same as what’s found there:

  commit.cleanup

This setting overrides the default of the --cleanup option in git commit. Changing the default can be useful when you always want to keep lines that begin with the comment character (core.commentChar, default #) in your log message, in which case you would do git config commit.cleanup whitespace (note that you will have to remove the help lines that begin with the comment character in the commit log template yourself, if you do this).  commit.gpgSign

A boolean to specify whether all commits should be GPG signed. Use of this option when doing operations such as rebase can result in a large number of commits being signed. It may be convenient to use an agent to avoid typing your GPG passphrase several times.  commit.status

A boolean to enable/disable inclusion of status information in the commit message template when using an editor to prepare the commit message. Defaults to true.  commit.template

Specify the pathname of a file to use as the template for new commit messages.  commit.verbose

A boolean or int to specify the level of verbosity with git commit.

## HOOKS

This command can run commit-msg, prepare-commit-msg, pre-commit, post-commit and post-rewrite hooks. See [githooks[5] ](/docs/githooks) for more information.

## FILES

  $GIT_DIR/COMMIT_EDITMSG

This file contains the commit message of a commit in progress. If git commit exits due to an error before creating a commit, any commit message that has been provided by the user (e.g., in an editor session) will be available in this file, but will be overwritten by the next invocation of git commit.

## SEE ALSO

[git-add[1] ](/docs/git-add), [git-rm[1] ](/docs/git-rm), [git-mv[1] ](/docs/git-mv), [git-merge[1] ](/docs/git-merge), [git-commit-tree[1] ](/docs/git-commit-tree)

## GIT

Part of the [git[1] ](/docs/git) suite

### commit
