---
title: "git git-config: EXAMPLES"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: EXAMPLES."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-5.md
  - by-subject/git/general/git-git-config-7.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: EXAMPLES.

## EXAMPLES

Given a .git/config like this:

```
#
# This is the config file, and
# a '#' or ';' character indicates
# a comment
#

; core variables
[core]
	; Don't trust file modes
	filemode = false

; Our diff algorithm
[diff]
	external = /usr/local/bin/diff-wrapper
	renames = true

; Proxy settings
[core]
	gitproxy=proxy-command for kernel.org
	gitproxy=default-proxy ; for all the rest

; HTTP
[http]
	sslVerify
[http "https://weak.example.com"]
	sslVerify = false
	cookieFile = /tmp/cookie.txt
```

you can set the filemode to true with

```
% git config set core.filemode true
```

The hypothetical proxy command entries actually have a postfix to discern what URL they apply to. Here is how to change the entry for kernel.org to "ssh".

```
% git config set --value='for kernel.org$' core.gitproxy '"ssh" for kernel.org'
```

This makes sure that only the key/value pair for kernel.org is replaced.

To delete the entry for renames, do

```
% git config unset diff.renames
```

If you want to delete an entry for a multivar (like core.gitproxy above), you have to provide a regex matching the value of exactly one line.

To query the value for a given key, do

```
% git config get core.filemode
```

or, to query a multivar:

```
% git config get --value="for kernel.org$" core.gitproxy
```

If you want to know all the values for a multivar, do:

```
% git config get --all --show-names core.gitproxy
```

If you like to live dangerously, you can replace all core.gitproxy by a new one with

```
% git config set --all core.gitproxy ssh
```

However, if you really only want to replace the line for the default proxy, i.e. the one without a "for …​" postfix, do something like this:

```
% git config set --value='! for ' core.gitproxy ssh
```

To actually match only values with an exclamation mark, you have to

```
% git config set --value='[!]' section.key value
```

To add a new proxy, without altering any of the existing ones, use

## EXAMPLES (cont. 1)

```
% git config set --append core.gitproxy '"proxy-command" for example.com'
```

An example to use customized color from the configuration in your script:

```
#!/bin/sh
WS=$(git config get --type=color --default="blue reverse" color.diff.whitespace)
RESET=$(git config get --type=color --default="reset" "")
echo "${WS}your whitespace color or blue reverse${RESET}"
```

For URLs in https://weak.example.com, http.sslVerify is set to false, while it is set to true for all others:

```
% git config get --type=bool --url=https://good.example.com http.sslverify
true
% git config get --type=bool --url=https://weak.example.com http.sslverify
false
% git config get --url=https://weak.example.com http
http.cookieFile /tmp/cookie.txt
http.sslverify false
```

## CONFIGURATION FILE

The Git configuration file contains a number of variables that affect the Git commands' behavior. The files .git/config and optionally config.worktree (see the "CONFIGURATION FILE" section of [git-worktree[1] ](/docs/git-worktree)) in each repository are used to store the configuration for that repository, and $HOME/.gitconfig is used to store a per-user configuration as fallback values for the .git/config file. The file /etc/gitconfig can be used to store a system-wide default configuration.

The configuration variables are used by both the Git plumbing and the porcelain commands. The variables are divided into sections, wherein the fully qualified variable name of the variable itself is the last dot-separated segment and the section name is everything before the last dot. The variable names are case-insensitive, allow only alphanumeric characters and -, and must start with an alphabetic character. Some variables may appear multiple times; we say then that the variable is multivalued.
