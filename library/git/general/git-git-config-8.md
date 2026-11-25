---
title: "git git-config: Conditional includes"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Conditional includes."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-7.md
  - by-subject/git/general/git-git-config-9.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Conditional includes.

## Conditional includes

You can conditionally include a config file from another by setting an includeIf.<condition>.path variable to the name of the file to be included.

The condition starts with a keyword followed by a colon and some data whose format and meaning depends on the keyword. Supported keywords are:

  gitdir

The data that follows the keyword gitdir and a colon is used as a glob pattern. If the location of the .git directory matches the pattern, the include condition is met.

The .git location may be auto-discovered, or come from $GIT_DIR environment variable. If the repository is auto-discovered via a .git file (e.g. from submodules, or a linked worktree), the .git location would be the final location where the .git directory is, not where the .git file is.

The pattern can contain standard globbing wildcards and two additional ones, / and /, that can match multiple path components. Please refer to [gitignore[5] ](/docs/gitignore) for details. For convenience:

-

If the pattern starts with ~/, ~ will be substituted with the content of the environment variable HOME.
-

If the pattern starts with ./, it is replaced with the directory containing the current config file.
-

If the pattern does not start with either ~/, ./ or /, / will be automatically prepended. For example, the pattern foo/bar becomes /foo/bar and would match /any/path/to/foo/bar.
-

If the pattern ends with /, ** will be automatically added. For example, the pattern foo/ becomes foo/**. In other words, it matches "foo" and everything inside, recursively.     gitdir/i

This is the same as gitdir except that matching is done case-insensitively (e.g. on case-insensitive file systems)  worktree

The data that follows the keyword worktree and a colon is used as a glob pattern. If the working directory of the current worktree matches the pattern, the include condition is met.

## Conditional includes (cont. 1)

The worktree location is the path where files are checked out (as returned by git rev-parse --show-toplevel). This is different from gitdir, which matches the .git directory path. In a linked worktree, the worktree path is the directory where that worktree’s files are located, not the main repository’s .git directory.

The pattern uses the same glob syntax as gitdir (including ~/, ./, **/, and trailing-/ prefix matching). This condition will never match in a bare repository (which has no worktree).

Unlike gitdir, the worktree condition currently matches only the realpath-resolved worktree location. If the working tree was entered via a symbolic link, a pattern that uses the symbolic-link spelling may not match; use the real path instead.

This is useful when you want to apply configuration based on where the working tree is located on the filesystem. For example, a contributor who works on the same project both personally and as an employee can use different user.name and user.email values depending on which directory the worktree is checked out under:

```
[includeIf "worktree:/home/user/work/"]
    path = ~/.config/git/work.inc
[includeIf "worktree:/home/user/personal/"]
    path = ~/.config/git/personal.inc
```

While extensions.worktreeConfig (see [git-worktree[1] ](/docs/git-worktree)) also supports per-worktree configuration, it stores the config inside each repository’s .git/config.worktree file and requires running git config --worktree inside each worktree individually. In contrast, includeIf "worktree:..." can be set once in a global or system-level configuration file (e.g. ~/.config/git/config) and applies to all repositories at once based on their worktree location.   worktree/i

This is the same as worktree except that matching is done case-insensitively (e.g. on case-insensitive file systems)  onbranch
