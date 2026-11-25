---
title: "git git-config: Variables (cont. 146)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 146)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-84.md
  - by-subject/git/general/git-git-config-86.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 146).

## Variables (cont. 146)

By default, [git-status[1] ](/docs/git-status) shows paths relative to the current directory. Setting this variable to false shows paths relative to the repository root (this was the default for Git prior to v1.5.4).  status.short

Set to true to enable --short by default in [git-status[1] ](/docs/git-status). The option --no-short takes precedence over this variable.  status.branch

Set to true to enable --branch by default in [git-status[1] ](/docs/git-status). The option --no-branch takes precedence over this variable.  status.aheadBehind

Set to true to enable --ahead-behind and false to enable --no-ahead-behind by default in [git-status[1] ](/docs/git-status) for non-porcelain status formats. Defaults to true.  status.compareBranches

A space-separated list of branch comparison specifiers to use in [git-status[1] ](/docs/git-status). Currently, only @{upstream} and @{push} are supported. They are interpreted as branch@{upstream} and branch@{push} for the current branch.

If not set, the default behavior is equivalent to @{upstream}, which compares against the configured upstream tracking branch.

The entries are shown in the order they appear in the configuration. Duplicate entries that resolve to the same ref are suppressed after their first occurrence, so @{push} @{upstream} @{push} shows at most two comparisons. When @{upstream} and @{push} resolve to the same remote-tracking branch, only one comparison is shown.

Example:

```
[status]
	compareBranches = @{upstream} @{push}
```

This would show comparisons against both the configured upstream and push tracking branches for the current branch.   status.displayCommentPrefix

If set to true, [git-status[1] ](/docs/git-status) will insert a comment prefix before each output line (starting with core.commentChar, i.e. # by default). This was the behavior of [git-status[1] ](/docs/git-status) in Git 1.8.4 and previous. Defaults to false.  status.renameLimit

## Variables (cont. 147)

The number of files to consider when performing rename detection in [git-status[1] ](/docs/git-status) and [git-commit[1] ](/docs/git-commit). Defaults to the value of diff.renameLimit.  status.renames

Whether and how Git detects renames in [git-status[1] ](/docs/git-status) and [git-commit[1] ](/docs/git-commit) . If set to "false", rename detection is disabled. If set to "true", basic rename detection is enabled. If set to "copies" or "copy", Git will detect copies, as well. Defaults to the value of diff.renames.  status.showStash

If set to true, [git-status[1] ](/docs/git-status) will display the number of entries currently stashed away. Defaults to false.  status.showUntrackedFiles

By default, [git-status[1] ](/docs/git-status) and [git-commit[1] ](/docs/git-commit) show files which are not currently tracked by Git. Directories which contain only untracked files, are shown with the directory name only. Showing untracked files means that Git needs to lstat() all the files in the whole repository, which might be slow on some systems. So, this variable controls how the commands display the untracked files. Possible values are:

-

no - Show no untracked files.
-

normal - Show untracked files and directories.
-

all - Show also individual files in untracked directories.

If this variable is not specified, it defaults to normal. All usual spellings for Boolean value true are taken as normal and false as no. This variable can be overridden with the -u|--untracked-files option of [git-status[1] ](/docs/git-status) and [git-commit[1] ](/docs/git-commit).   status.submoduleSummary
