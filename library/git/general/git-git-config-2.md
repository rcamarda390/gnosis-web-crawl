---
title: "git git-config: OPTIONS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: OPTIONS."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-3.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: OPTIONS.

## OPTIONS

  --replace-all

Default behavior is to replace at most one line. This replaces all lines matching the key (and optionally --value=<pattern>).  --append

Adds a new line to the option without altering any existing values. This is the same as providing --value=^$ in set.  --comment <message>

Append a comment at the end of new or modified lines.

If <message> begins with one or more whitespaces followed by #, it is used as-is. If it begins with #, a space is prepended before it is used. Otherwise, a string " # " (a space followed by a hash followed by a space) is prepended to it. The resulting string is placed immediately after the value defined for the variable. The <message> must not contain linefeed characters (no multi-line comments are permitted).   --all

With get, return all values for a multi-valued key.  --regexp

With get, interpret the name as a regular expression. Regular expression matching is currently case-sensitive and done against a canonicalized version of the key in which section and variable names are lowercased, but subsection names are not.  --url=<URL>

When given a two-part <name> as <section>.<key>, the value for <section>.<URL>.<key> whose <URL> part matches the best to the given URL is returned (if no such key exists, the value for <section>.<key> is used as a fallback). When given just the <section> as name, do so for all the keys in the section and list them. Returns error code 1 if no value is found.  --global

For writing options: write to global ~/.gitconfig file rather than the repository .git/config, write to $XDG_CONFIG_HOME/git/config file if this file exists and the ~/.gitconfig file doesn’t.

For reading options: read only from global ~/.gitconfig and from $XDG_CONFIG_HOME/git/config rather than from all available files.

See also FILES.   --system

For writing options: write to system-wide $(prefix)/etc/gitconfig rather than the repository .git/config.

## OPTIONS (cont. 1)

For reading options: read only from system-wide $(prefix)/etc/gitconfig rather than from all available files.

See also FILES.   --local

For writing options: write to the repository .git/config file. This is the default behavior.

For reading options: read only from the repository .git/config rather than from all available files.

See also FILES.   --worktree

Similar to --local except that $GIT_DIR/config.worktree is read from or written to if extensions.worktreeConfig is enabled. If not it’s the same as --local. Note that $GIT_DIR is equal to $GIT_COMMON_DIR for the main working tree, but is of the form $GIT_DIR/worktrees/<id>/ for other working trees. See [git-worktree[1] ](/docs/git-worktree) to learn how to enable extensions.worktreeConfig.  -f <config-file>  --file <config-file>

For writing options: write to the specified file rather than the repository .git/config.

For reading options: read only from the specified file rather than from all available files.

See also FILES.   --blob <blob>

Similar to --file but use the given blob instead of a file. E.g. you can use master:.gitmodules to read values from the file .gitmodules in the master branch. See "SPECIFYING REVISIONS" section in [gitrevisions[7] ](/docs/gitrevisions) for a more complete list of ways to spell blob names.  --value=<pattern>  --no-value

With get, set, and unset, match only against <pattern>. The pattern is an extended regular expression unless --fixed-value is given.

Use --no-value to unset <pattern>.   --fixed-value

When used with --value=<pattern>, treat <pattern> as an exact string instead of a regular expression. This will restrict the name/value pairs that are matched to only those where the value is exactly equal to <pattern>.  --type <type>

git config will ensure that any input or output is valid under the given type constraint(s), and will canonicalize outgoing values in <type>'s canonical form.

Valid <type>'s include:

-
