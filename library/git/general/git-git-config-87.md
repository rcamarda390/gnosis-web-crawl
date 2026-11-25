---
title: "git git-config: Variables (cont. 150)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 150)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-86.md
  - by-subject/git/general/git-git-config-88.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 150).

## Variables (cont. 150)

This sets the gitdir path for submodule <name>. This configuration is respected when extensions.submodulePathConfig is enabled, otherwise it has no effect. When enabled, this config becomes the single source of truth for submodule gitdir paths and Git will error if it is missing. See [git-config[1] ](/docs/git-config) for details.  submodule.active

A repeated field which contains a pathspec used to match against a submodule’s path to determine if the submodule is of interest to git commands. See [gitsubmodules[7] ](/docs/gitsubmodules) for details.  submodule.recurse

A boolean indicating if commands should enable the --recurse-submodules option by default. Defaults to false.

When set to true, it can be deactivated via the --no-recurse-submodules option. Note that some Git commands lacking this option may call some of the above commands affected by submodule.recurse; for instance git remote update will call git fetch but does not have a --no-recurse-submodules option. For these commands a workaround is to temporarily change the configuration value by using git -c submodule.recurse=0.

The following list shows the commands that accept --recurse-submodules and whether they are supported by this setting.

-

checkout, fetch, grep, pull, push, read-tree, reset, restore and switch are always supported.
-

clone and ls-files are not supported.
-

branch is supported only if submodule.propagateBranches is enabled     submodule.propagateBranches

[EXPERIMENTAL] A boolean that enables branching support when using --recurse-submodules or submodule.recurse=true. Enabling this will allow certain commands to accept --recurse-submodules and certain commands that already accept --recurse-submodules will now consider branches. Defaults to false.  submodule.fetchJobs

## Variables (cont. 151)

Specifies how many submodules are fetched/cloned at the same time. A positive integer allows up to that number of submodules fetched in parallel. A value of 0 will give some reasonable default. If unset, it defaults to 1.  submodule.alternateLocation

Specifies how the submodules obtain alternates when submodules are cloned. Possible values are no, superproject. By default no is assumed, which doesn’t add references. When the value is set to superproject the submodule to be cloned computes its alternates location relative to the superprojects alternate.  submodule.alternateErrorStrategy

Specifies how to treat errors with the alternates for a submodule as computed via submodule.alternateLocation. Possible values are ignore, info, die. Default is die. Note that if set to ignore or info, and if there is an error with the computed alternate, the clone proceeds as if no alternate was specified.  tag.forceSignAnnotated

A boolean to specify whether annotated tags created should be GPG signed. If --annotate is specified on the command line, it takes precedence over this option.  tag.sort

This variable controls the sort ordering of tags when displayed by [git-tag[1] ](/docs/git-tag). Without the --sort=<value> option provided, the value of this variable will be used as the default.  tag.gpgSign

A boolean to specify whether all tags should be GPG signed. Use of this option when running in an automated script can result in a large number of tags being signed. It is therefore convenient to use an agent to avoid typing your GPG passphrase several times. Note that this option doesn’t affect tag signing behavior enabled by -u <keyid> or --local-user=<keyid> options.  tar.umask

This variable can be used to restrict the permission bits of tar archive entries. The default is 0002, which turns off the world write bit. The special value "user" indicates that the archiving user’s umask will be used instead. See umask(2) and [git-archive[1] ](/docs/git-archive).
