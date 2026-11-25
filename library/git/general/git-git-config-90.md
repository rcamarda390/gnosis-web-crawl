---
title: "git git-config: Variables (cont. 156)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 156)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-89.md
  - by-subject/git/general/git-git-config-91.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 156).

## Variables (cont. 156)

Note that $ARG in the user’s command is only replaced once and that the original way of replacing $ARG is not safe.

When both trailer.<key-alias>.cmd and trailer.<key-alias>.command are given for the same <key-alias>, trailer.<key-alias>.cmd is used and trailer.<key-alias>.command is ignored.   trailer.<key-alias>.cmd

This option can be used to specify a shell command that will be called once to automatically add a trailer with the specified <key-alias>, and then called each time a --trailer <key-alias>=<value> argument is specified to modify the <value> of the trailer that this option would produce.

When the specified command is first called to add a trailer with the specified <key-alias>, the behavior is as if a special --trailer <key-alias>=<value> argument was added at the beginning of [git-interpret-trailers[1] ](/docs/git-interpret-trailers), where <value> is taken to be the standard output of the command with any leading and trailing whitespace trimmed off.

If some --trailer <key-alias>=<value> arguments are also passed on the command line, the command is called again once for each of these arguments with the same <key-alias>. And the <value> part of these arguments, if any, will be passed to the command as its first argument. This way the command can produce a <value> computed from the <value> passed in the --trailer <key-alias>=<value> argument.   transfer.credentialsInUrl

A configured URL can contain plaintext credentials in the form <protocol>://<user>:<password>@<domain>/<path>. You may want to warn or forbid the use of such configuration (in favor of using [git-credential[1] ](/docs/git-credential)). This will be used on [git-clone[1] ](/docs/git-clone), [git-fetch[1] ](/docs/git-fetch), [git-push[1] ](/docs/git-push), and any other direct use of the configured URL.

Note that this is currently limited to detecting credentials in remote.<name>.url configuration; it won’t detect credentials in remote.<name>.pushurl configuration.

## Variables (cont. 157)

You might want to enable this to prevent inadvertent credentials exposure, e.g. because:

-

The OS or system where you’re running git may not provide a way or otherwise allow you to configure the permissions of the configuration file where the username and/or password are stored.
-

Even if it does, having such data stored "at rest" might expose you in other ways, e.g. a backup process might copy the data to another system.
-

The git programs will pass the full URL to one another as arguments on the command-line, meaning the credentials will be exposed to other unprivileged users on systems that allow them to see the full process list of other users. On linux the "hidepid" setting documented in procfs(5) allows for configuring this behavior.

If such concerns don’t apply to you then you probably don’t need to be concerned about credentials exposure due to storing sensitive data in git’s configuration files. If you do want to use this, set transfer.credentialsInUrl to one of these values:
-

allow (default): Git will proceed with its activity without warning.
-

warn: Git will write a warning message to stderr when parsing a URL with a plaintext credential.
-

die: Git will write a failure message to stderr when parsing a URL with a plaintext credential.     transfer.fsckObjects

When fetch.fsckObjects or receive.fsckObjects are not set, the value of this variable is used instead. Defaults to false.

When set, the fetch or receive will abort in the case of a malformed object or a link to a nonexistent object. In addition, various other issues are checked for, including legacy issues (see fsck.<msg-id>), and potential security issues like the existence of a .GIT directory or a malicious .gitmodules file (see the release notes for v2.2.1 and v2.17.1 for details). Other sanity and security checks may be added in future releases.
