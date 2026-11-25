---
title: "git git-config: Variables (cont. 142)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 142)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-82.md
  - by-subject/git/general/git-git-config-84.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 142).

## Variables (cont. 142)

Number of messages to be sent per connection, after that a relogin will happen. If the value is 0 or undefined, send all messages in one connection. See also the --batch-size option of [git-send-email[1] ](/docs/git-send-email).  sendemail.smtpReloginDelay

Seconds to wait before reconnecting to the smtp server. See also the --relogin-delay option of [git-send-email[1] ](/docs/git-send-email).  sendemail.forbidSendmailVariables

To avoid common misconfiguration mistakes, [git-send-email[1] ](/docs/git-send-email) will abort with a warning if any configuration options for sendmail exist. Set this variable to bypass the check.  sequence.editor

Text editor used by git rebase -i for editing the rebase instruction file. The value is meant to be interpreted by the shell when it is used. It can be overridden by the GIT_SEQUENCE_EDITOR environment variable. When not configured, the default commit message editor is used instead.  showBranch.default

The default set of branches for [git-show-branch[1] ](/docs/git-show-branch). See [git-show-branch[1] ](/docs/git-show-branch).  sideband.allowControlCharacters

By default, control characters that are delivered via the sideband are masked, except ANSI color sequences. This prevents potentially unwanted ANSI escape sequences from being sent to the terminal. Use this config setting to override this behavior (the value can be a comma-separated list of the following keywords):

  color

Allow ANSI color sequences, line feeds and horizontal tabs, but mask all other control characters. This is the default.  cursor

Allow control sequences that move the cursor. This is disabled by default.  erase

Allow control sequences that erase characters. This is disabled by default.  false

Mask all control characters other than line feeds and horizontal tabs.  true

Allow all control characters to be sent to the terminal.       sideband.<url>.*

## Variables (cont. 143)

Apply the sideband.* option selectively to specific URLs. The same URL matching logic applies as for http.<url>.* settings.  sparse.expectFilesOutsideOfPatterns

Typically with sparse checkouts, files not matching any sparsity patterns are marked with a SKIP_WORKTREE bit in the index and are missing from the working tree. Accordingly, Git will ordinarily check whether files with the SKIP_WORKTREE bit are in fact present in the working tree contrary to expectations. If Git finds any, it marks those paths as present by clearing the relevant SKIP_WORKTREE bits. This option can be used to tell Git that such present-despite-skipped files are expected and to stop checking for them.

The default is false, which allows Git to automatically recover from the list of files in the index and working tree falling out of sync.

Set this to true if you are in a setup where some external factor relieves Git of the responsibility for maintaining the consistency between the presence of working tree files and sparsity patterns. For example, if you have a Git-aware virtual file system that has a robust mechanism for keeping the working tree and the sparsity patterns up to date based on access patterns.

Regardless of this setting, Git does not check for present-despite-skipped files unless sparse checkout is enabled, so this config option has no effect unless core.sparseCheckout is true.   splitIndex.maxPercentChange
