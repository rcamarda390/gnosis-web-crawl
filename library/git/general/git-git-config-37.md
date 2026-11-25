---
title: "git git-config: Variables (cont. 50)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 50)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-36.md
  - by-subject/git/general/git-git-config-38.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 50).

## Variables (cont. 50)

Controls which diff tool is used by [git-difftool[1] ](/docs/git-difftool) when the -g/--gui flag is specified. This variable overrides the value configured in merge.guitool. The list below shows the valid built-in values. Any other value is treated as a custom diff tool and requires that a corresponding difftool.<guitool>.cmd variable is defined.

-

araxis
-

bc
-

codecompare
-

deltawalker
-

diffmerge
-

diffuse
-

ecmerge
-

emerge
-

examdiff
-

guiffy
-

gvimdiff
-

kdiff3
-

kompare
-

meld
-

nvimdiff
-

opendiff
-

p4merge
-

smerge
-

tkdiff
-

vimdiff
-

vscode
-

winmerge
-

xxdiff     difftool.<tool>.cmd

Specify the command to invoke the specified diff tool. The specified command is evaluated in shell with the following variables available: LOCAL is set to the name of the temporary file containing the contents of the diff pre-image and REMOTE is set to the name of the temporary file containing the contents of the diff post-image.

See the --tool=<tool> option in [git-difftool[1] ](/docs/git-difftool) for more details.   difftool.<tool>.path

Override the path for the given tool. This is useful in case your tool is not in the PATH.  difftool.trustExitCode

Exit difftool if the invoked diff tool returns a non-zero exit status.

See the --trust-exit-code option in [git-difftool[1] ](/docs/git-difftool) for more details.   difftool.prompt

Prompt before each invocation of the diff tool.  difftool.guiDefault

Set true to use the diff.guitool by default (equivalent to specifying the --gui argument), or auto to select diff.guitool or diff.tool depending on the presence of a DISPLAY environment variable value. The default is false, where the --gui argument must be provided explicitly for the diff.guitool to be used.  extensions.*

Unless otherwise stated, is an error to specify an extension if core.repositoryFormatVersion is not 1. See [gitrepository-layout[5] ](/docs/gitrepository-layout).

  compatObjectFormat

## Variables (cont. 51)

Specify a compatibility hash algorithm to use. The acceptable values are sha1 and sha256. The value specified must be different from the value of extensions.objectFormat. This allows client level interoperability between git repositories whose objectFormat matches this compatObjectFormat. In particular when fully implemented the pushes and pulls from a repository in whose objectFormat matches compatObjectFormat. As well as being able to use oids encoded in compatObjectFormat in addition to oids encoded with objectFormat to locally specify objects.

Note that the functionality enabled by this extension is incomplete and subject to change. It currently exists only to allow development and testing of the underlying feature and is not designed to be enabled by end users.   noop

This extension does not change git’s behavior at all. It is useful only for testing format-1 compatibility.

For historical reasons, this extension is respected regardless of the core.repositoryFormatVersion setting.   noop-v1

This extension does not change git’s behavior at all. It is useful only for testing format-1 compatibility.  objectFormat

Specify the hash algorithm to use. The acceptable values are sha1 and sha256. If not specified, sha1 is assumed.

Note that this setting should only be set by [git-init[1] ](/docs/git-init) or [git-clone[1] ](/docs/git-clone). Trying to change it after initialization will not work and will produce hard-to-diagnose issues.   partialClone

When enabled, indicates that the repo was created with a partial clone (or later performed a partial fetch) and that the remote may have omitted sending certain unwanted objects. Such a remote is called a "promisor remote" and it promises that all such omitted objects can be fetched from it in the future.

The value of this key is the name of the promisor remote.

For historical reasons, this extension is respected regardless of the core.repositoryFormatVersion setting.   preciousObjects
