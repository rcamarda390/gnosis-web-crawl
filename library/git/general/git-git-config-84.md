---
title: "git git-config: Variables (cont. 144)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 144)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-83.md
  - by-subject/git/general/git-git-config-85.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 144).

## Variables (cont. 144)

When the split index feature is used, this specifies the percent of entries the split index can contain compared to the total number of entries in both the split index and the shared index before a new shared index is written. The value should be between 0 and 100. If the value is 0, then a new shared index is always written; if it is 100, a new shared index is never written. By default, the value is 20, so a new shared index is written if the number of entries in the split index would be greater than 20 percent of the total number of entries. See [git-update-index[1] ](/docs/git-update-index).  splitIndex.sharedIndexExpire

When the split index feature is used, shared index files that were not modified since the time this variable specifies will be removed when a new shared index file is created. The value "now" expires all entries immediately, and "never" suppresses expiration altogether. The default value is "2.weeks.ago". Note that a shared index file is considered modified (for the purpose of expiration) each time a new split-index file is either created based on it or read from it. See [git-update-index[1] ](/docs/git-update-index).  ssh.variant

By default, Git determines the command line arguments to use based on the basename of the configured SSH command (configured using the environment variable GIT_SSH or GIT_SSH_COMMAND or the config setting core.sshCommand). If the basename is unrecognized, Git will attempt to detect support of OpenSSH options by first invoking the configured SSH command with the -G (print configuration) option and will subsequently use OpenSSH options (if that is successful) or no options besides the host and remote command (if it fails).

## Variables (cont. 145)

The config variable ssh.variant can be set to override this detection. Valid values are ssh (to use OpenSSH options), plink, putty, tortoiseplink, simple (no options except the host and remote command). The default auto-detection can be explicitly requested using the value auto. Any other value is treated as ssh. This setting can also be overridden via the environment variable GIT_SSH_VARIANT.

The current command-line parameters used for each variant are as follows:

-

ssh - [-p port] [-4] [-6] [-o option] [username@]host command
-

simple - [username@]host command
-

plink or putty - [-P port] [-4] [-6] [username@]host command
-

tortoiseplink - [-P port] [-4] [-6] -batch [username@]host command

Except for the simple variant, command-line parameters are likely to change as git gains new features.

  stash.index

 If this is set to true, git stash apply and git stash pop will behave as if --index was supplied. Defaults to false. See the descriptions in [git-stash[1] ](/docs/git-stash).

This also affects invocations of [git-stash[1] ](/docs/git-stash) via --autostash from commands like [git-merge[1] ](/docs/git-merge), [git-rebase[1] ](/docs/git-rebase), and [git-pull[1] ](/docs/git-pull).   stash.showIncludeUntracked

If this is set to true, the git stash show command will show the untracked files of a stash entry. Defaults to false. See the description of the 'show' command in [git-stash[1] ](/docs/git-stash).  stash.showPatch

If this is set to true, the git stash show command without an option will show the stash entry in patch form. Defaults to false. See the description of the 'show' command in [git-stash[1] ](/docs/git-stash).  stash.showStat

If this is set to true, the git stash show command without an option will show a diffstat of the stash entry. Defaults to true. See the description of the 'show' command in [git-stash[1] ](/docs/git-stash).  status.relativePaths
