---
title: "git git-clone: OPTIONS (cont. 7)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-clone
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-clone: OPTIONS (cont. 7)."
relates_to:
  - by-subject/git/general/git-git-clone.md
  - by-subject/git/general/git-git-clone-4.md
  - by-subject/git/general/git-git-clone-6.md
---

# git git-clone

> Source: https://git-scm.com/docs/git-clone · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-clone: OPTIONS (cont. 7).

## OPTIONS (cont. 7)

Instead of placing the cloned repository where it is supposed to be, place the cloned repository at the specified directory, then make a filesystem-agnostic Git symbolic link to there. The result is Git repository can be separated from working tree.  --ref-format=<ref-format>

Specify the given ref storage format for the repository. The valid values are:

  files

for loose files with packed-refs. This is the default.  reftable

for the reftable format.     -j<n>  --jobs=<n>

The number of submodules fetched at the same time. Defaults to the submodule.fetchJobs option.  <repository>

The (possibly remote) <repository> to clone from. See the GIT URLS section below for more information on specifying repositories.  <directory>

The name of a new directory to clone into. The "humanish" part of the source repository is used if no <directory> is explicitly given (repo for /path/to/repo.git and foo for host.xz:foo/.git). Cloning into an existing directory is only allowed if the directory is empty.  --bundle-uri=<uri>

Before fetching from the remote, fetch a bundle from the given <uri> and unbundle the data into the local repository. The refs in the bundle will be stored under the hidden refs/bundle/* namespace. This option is incompatible with --depth, --shallow-since, and --shallow-exclude.

## GIT URLS

In general, URLs contain information about the transport protocol, the address of the remote server, and the path to the repository. Depending on the transport protocol, some of this information may be absent.

Git supports ssh, git, http, and https protocols (in addition, ftp and ftps can be used for fetching, but this is inefficient and deprecated; do not use them).

The native transport (i.e. git:// URL) does no authentication and should be used with caution on unsecured networks.

The following syntaxes may be used with them:

-

ssh://[<user>@]<host>[:<port>]/<path-to-git-repo>
-

git://<host>[:<port>]/<path-to-git-repo>
-

http[s]://<host>[:<port>]/<path-to-git-repo>
-

ftp[s]://<host>[:<port>]/<path-to-git-repo>

An alternative scp-like syntax may also be used with the ssh protocol:

-

[<user>@]<host>:/<path-to-git-repo>

This syntax is only recognized if there are no slashes before the first colon. This helps differentiate a local path that contains a colon. For example the local path foo:bar could be specified as an absolute path or ./foo:bar to avoid being misinterpreted as an ssh url.

The ssh and git protocols additionally support ~<username> expansion:

-

ssh://[<user>@]<host>[:<port>]/~<user>/<path-to-git-repo>
-

git://<host>[:<port>]/~<user>/<path-to-git-repo>
-

[<user>@]<host>:~<user>/<path-to-git-repo>

For local repositories, also supported by Git natively, the following syntaxes may be used:

-

/path/to/repo.git/
-

file:///path/to/repo.git/

These two syntaxes are mostly equivalent, except the former implies --local option.

git clone, git fetch and git pull, but not git push, will also accept a suitable bundle file. See [git-bundle[1] ](/docs/git-bundle).

When Git doesn’t know how to handle a certain transport protocol, it attempts to use the remote-<transport> remote helper, if one exists. To explicitly request a remote helper, the following syntax may be used:

-

<transport>::<address>
