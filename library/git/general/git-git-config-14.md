---
title: "git git-config: Variables (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 4)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-13.md
  - by-subject/git/general/git-git-config-15.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 4).

## Variables (cont. 4)

Shown when [git-switch[1] ](/docs/git-switch) refuses to detach HEAD without the explicit --detach option.  updateSparsePath

Shown when either [git-add[1] ](/docs/git-add) or [git-rm[1] ](/docs/git-rm) is asked to update index entries outside the current sparse checkout.  waitingForEditor

Shown when Git is waiting for editor input. Relevant when e.g. the editor is not launched inside the terminal.  worktreeAddOrphan

Shown when the user tries to create a worktree from an invalid reference, to tell the user how to create a new unborn branch instead.       alias.*  alias.*.command

Command aliases for the [git[1] ](/docs/git) command wrapper. Aliases can be defined using two syntaxes:

1.

Without a subsection, e.g., [alias] co = checkout. The alias name ("co" in this example) is limited to ASCII alphanumeric characters and -, and is matched case-insensitively.
1.

With a subsection, e.g., [alias "co"] command = checkout. The alias name can contain any characters (except for newlines and NUL bytes), including UTF-8, and is matched case-sensitively as raw bytes. You define the action of the alias in the command.

Examples:

```
# Without subsection (ASCII alphanumeric and dash only)
[alias]
    co = checkout
    st = status

# With subsection (allows any characters, including UTF-8)
[alias "hämta"]
    command = fetch
[alias "rätta till"]
    command = commit --amend
```

With a Git alias defined, e.g.,

```
$ git config --global alias.last "cat-file commit HEAD"
# Which is equivalent to
$ git config --global alias.last.command "cat-file commit HEAD"
```

git last is equivalent to git cat-file commit HEAD.

To avoid confusion and troubles with script usage, aliases that hide existing Git commands are ignored except for deprecated commands. Arguments are split by spaces, the usual shell quoting and escaping are supported. A quote pair or a backslash can be used to quote them.

## Variables (cont. 5)

Note that the first word of an alias does not necessarily have to be a command. It can be a command-line option that will be passed into the invocation of git. In particular, this is useful when used with -c to pass in one-time configurations or -p to force pagination. For example, loud-rebase = -c commit.verbose=true rebase can be defined such that running git loud-rebase would be equivalent to git -c commit.verbose=true rebase. Also, ps = -p status would be a helpful alias since git ps would paginate the output of git status where the original command does not.

If the alias expansion is prefixed with an exclamation point, it will be treated as a shell command. For example, defining alias.new = !gitk --all --not ORIG_HEAD, the invocation git new is equivalent to running the shell command gitk --all --not ORIG_HEAD. Note:

-

Shell commands will be executed from the top-level directory of a repository, which may not necessarily be the current directory.
-

GIT_PREFIX is set as returned by running git rev-parse --show-prefix from the original current directory. See [git-rev-parse[1] ](/docs/git-rev-parse).
-

Shell command aliases always receive any extra arguments provided to the Git command-line as positional arguments.

  -

Care should be taken if your shell alias is a "one-liner" script with multiple commands (e.g. in a pipeline), references multiple arguments, or is otherwise not able to handle positional arguments added at the end. For example: alias.cmd = "!echo $1 | grep $2" called as git cmd 1 2 will be executed as echo $1 | grep $2 1 2, which is not what you want.
  -

A convenient way to deal with this is to write your script operations in an inline function that is then called with any arguments from the command-line. For example alias.cmd = "!c() {  echo $1 | grep $2 ; }; c" will correctly execute the prior example.
  -

Setting GIT_TRACE=1 can help you debug the command being run for your alias.        am.keepcr
