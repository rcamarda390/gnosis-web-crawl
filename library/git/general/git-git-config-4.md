---
title: "git git-config: DEPRECATED MODES"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: DEPRECATED MODES."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-3.md
  - by-subject/git/general/git-git-config-5.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: DEPRECATED MODES.

## DEPRECATED MODES

The following modes have been deprecated in favor of subcommands. It is recommended to migrate to the new syntax.

  git config <name>

Replaced by git config get <name>.  git config <name> <value> [<value-pattern>]

Replaced by git config set [--value=<pattern>] <name> <value>.  -l  --list

Replaced by git config list.  --get <name> [<value-pattern>]

Replaced by git config get [--value=<pattern>] <name>.  --get-all <name> [<value-pattern>]

Replaced by git config get [--value=<pattern>] --all <name>.  --get-regexp <name-regexp>

Replaced by git config get --all --show-names --regexp <name-regexp>.  --get-urlmatch <name> <URL>

Replaced by git config get --url=<URL> <name>.  --get-color <name> [<default>]

Replaced by git config get --type=color [--default=<default>] <name>.  --add <name> <value>

Replaced by git config set --append <name> <value>.  --unset <name> [<value-pattern>]

Replaced by git config unset [--value=<pattern>] <name>.  --unset-all <name> [<value-pattern>]

Replaced by git config unset [--value=<pattern>] --all <name>.  --rename-section <old-name> <new-name>

Replaced by git config rename-section <old-name> <new-name>.  --remove-section <name>

Replaced by git config remove-section <name>.  -e  --edit

Replaced by git config edit.

## CONFIGURATION

pager.config is only respected when listing configuration, i.e., when using list or get which may return multiple results. The default is to use a pager.

## FILES

By default, git config will read configuration options from multiple files:

  $(prefix)/etc/gitconfig

System-wide configuration file.  $XDG_CONFIG_HOME/git/config  ~/.gitconfig

User-specific configuration files. When the XDG_CONFIG_HOME environment variable is not set or empty, $HOME/.config/ is used as $XDG_CONFIG_HOME.

These are also called "global" configuration files. If both files exist, both files are read in the order given above.   $GIT_DIR/config

Repository specific configuration file.  $GIT_DIR/config.worktree

This is optional and is only searched when extensions.worktreeConfig is present in $GIT_DIR/config.

You may also provide additional configuration parameters when running any git command by using the -c option. See [git[1] ](/docs/git) for details.

Options will be read from all of these files that are available. If the global or the system-wide configuration files are missing or unreadable they will be ignored. If the repository configuration file is missing or unreadable, git config will exit with a non-zero error code. An error message is produced if the file is unreadable, but not if it is missing.

The files are read in the order given above, with last value found taking precedence over values read earlier. When multiple values are taken then all values of a key from all files will be used.

By default, options are only written to the repository specific configuration file. Note that this also affects options like set and unset. git config will only ever change one file at a time.

You can limit which configuration sources are read from or written to by specifying the path of a file with the --file option, or by specifying a configuration scope with --system, --global, --local, or --worktree. For more, see OPTIONS above.
