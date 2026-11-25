---
title: "git git-config: Variables (cont. 42)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 42)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-32.md
  - by-subject/git/general/git-git-config-34.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 42).

## Variables (cont. 42)

When showing commit messages, also show notes which are stored in the given ref. The ref must be fully qualified. If the given ref does not exist, it is not an error but means that no notes should be printed.

This setting defaults to "refs/notes/commits", and it can be overridden by the GIT_NOTES_REF environment variable. See [git-notes[1] ](/docs/git-notes).   core.commitGraph

If true, then git will read the commit-graph file (if it exists) to parse the graph structure of commits. Defaults to true. See [git-commit-graph[1] ](/docs/git-commit-graph) for more information.  core.useReplaceRefs

If set to false, behave as if the --no-replace-objects option was given on the command line. See [git[1] ](/docs/git) and [git-replace[1] ](/docs/git-replace) for more information.  core.multiPackIndex

Use the multi-pack-index file to track multiple packfiles using a single index. See [git-multi-pack-index[1] ](/docs/git-multi-pack-index) for more information. Defaults to true.  core.sparseCheckout

Enable "sparse checkout" feature. See [git-sparse-checkout[1] ](/docs/git-sparse-checkout) for more information.  core.sparseCheckoutCone

Enables the "cone mode" of the sparse checkout feature. When the sparse-checkout file contains a limited set of patterns, this mode provides significant performance advantages. The "non-cone mode" can be requested to allow specifying more flexible patterns by setting this variable to false. See [git-sparse-checkout[1] ](/docs/git-sparse-checkout) for more information.  core.abbrev

Set the length object names are abbreviated to. If unspecified or set to "auto", an appropriate value is computed based on the approximate number of packed objects in your repository, which hopefully is enough for abbreviated object names to stay unique for some time. If set to "no", no abbreviation is made and the object names are shown in their full length. The minimum length is 4.  core.maxTreeDepth

## Variables (cont. 43)

The maximum depth Git is willing to recurse while traversing a tree (e.g., "a/b/cde/f" has a depth of 4). This is a fail-safe to allow Git to abort cleanly, and should not generally need to be adjusted. When Git is compiled with MSVC, the default is 512. Otherwise, the default is 2048.  credential.helper

Specify an external helper to be called when a username or password credential is needed; the helper may consult external storage to avoid prompting the user for the credentials. This is normally the name of a credential helper with possible arguments, but may also be an absolute path with arguments or, if preceded by !, shell commands.

Note that multiple helpers may be defined. See [gitcredentials[7] ](/docs/gitcredentials) for details and examples.   credential.interactive

By default, Git and any configured credential helpers will ask for user input when new credentials are required. Many of these helpers will succeed based on stored credentials if those credentials are still valid. To avoid the possibility of user interactivity from Git, set credential.interactive=false. Some credential helpers respect this option as well.  credential.useHttpPath

When acquiring credentials, consider the "path" component of an http or https URL to be important. Defaults to false. See [gitcredentials[7] ](/docs/gitcredentials) for more information.  credential.sanitizePrompt

By default, user names and hosts that are shown as part of the password prompt are not allowed to contain control characters (they will be URL-encoded by default). Configure this setting to false to override that behavior.  credential.protectProtocol

By default, Carriage Return characters are not allowed in the protocol that is used when Git talks to a credential helper. This setting allows users to override this default.  credential.username
