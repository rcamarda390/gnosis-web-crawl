---
title: "git git-config: Variables (cont. 14)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 14)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-18.md
  - by-subject/git/general/git-git-config-20.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 14).

## Variables (cont. 14)

The bundle.<id>.* keys are used to describe a single item in the bundle list, grouped under <id> for identification purposes.  bundle.<id>.uri

This string value defines the URI by which Git can reach the contents of this <id>. This URI may be a bundle file or another bundle list.  checkout.defaultRemote

When you run git checkout <something> or git switch <something> and only have one remote, it may implicitly fall back on checking out and tracking e.g. origin/<something>. This stops working as soon as you have more than one remote with a <something> reference. This setting allows for setting the name of a preferred remote that should always win when it comes to disambiguation. The typical use-case is to set this to origin.

Currently this is used by [git-switch[1] ](/docs/git-switch) and [git-checkout[1] ](/docs/git-checkout) when git checkout <something> or git switch <something> will checkout the <something> branch on another remote, and by [git-worktree[1] ](/docs/git-worktree) when git worktree add refers to a remote branch. This setting might be used for other checkout-like commands or functionality in the future.   checkout.guess

Provides the default value for the --guess or --no-guess option in git checkout and git switch. See [git-switch[1] ](/docs/git-switch) and [git-checkout[1] ](/docs/git-checkout).  checkout.workers

The number of parallel workers to use when updating the working tree. The default is one, i.e. sequential execution. If set to a value less than one, Git will use as many workers as the number of logical cores available. This setting and checkout.thresholdForParallelism affect all commands that perform checkout. E.g. checkout, clone, reset, sparse-checkout, etc.

## Variables (cont. 15)

|    Note  |   Parallel checkout usually delivers better performance for repositories located on SSDs or over NFS. For repositories on spinning disks and/or machines with a small number of cores, the default sequential checkout often performs better. The size and compression level of a repository might also influence how well the parallel version performs.  |      checkout.thresholdForParallelism

When running parallel checkout with a small number of files, the cost of subprocess spawning and inter-process communication might outweigh the parallelization gains. This setting allows you to define the minimum number of files for which parallel checkout should be attempted. The default is 100.  clean.requireForce

A boolean to make git-clean refuse to delete files unless -f is given. Defaults to true.  clone.defaultRemoteName

The name of the remote to create when cloning a repository. Defaults to origin. It can be overridden by passing the --origin command-line option to [git-clone[1] ](/docs/git-clone).  clone.rejectShallow

Reject cloning a repository if it is a shallow one; this can be overridden by passing the --reject-shallow option on the command line. See [git-clone[1] ](/docs/git-clone).  clone.filterSubmodules

If a partial clone filter is provided (see --filter in [git-rev-list[1] ](/docs/git-rev-list)) and --recurse-submodules is used, also apply the filter to submodules.  color.advice

A boolean to enable/disable color in hints (e.g. when a push failed, see advice.* for a list). May be set to always, false (or never) or auto (or true), in which case colors are used only when the error output goes to a terminal. If unset, then the value of color.ui is used (auto by default).  color.advice.hint

Use customized color for hints.  color.blame.highlightRecent

Specify the line annotation color for git blame --color-by-age depending upon the age of the line.
