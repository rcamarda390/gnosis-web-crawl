---
title: "git git-clone: GIT URLS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-clone
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-clone: GIT URLS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-clone.md
  - by-subject/git/general/git-git-clone-5.md
---

# git git-clone

> Source: https://git-scm.com/docs/git-clone · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-clone: GIT URLS (cont. 1).

## GIT URLS (cont. 1)

where <address> may be a path, a server and path, or an arbitrary URL-like string recognized by the specific remote helper being invoked. See [gitremote-helpers[7] ](/docs/gitremote-helpers) for details.

If there are a large number of similarly-named remote repositories and you want to use a different format for them (such that the URLs you use will be rewritten into URLs that work), you can create a configuration section of the form:

```
	[url "<actual-url-base>"]
		insteadOf = <other-url-base>
```

For example, with this:

```
	[url "git://git.host.xz/"]
		insteadOf = host.xz:/path/to/
		insteadOf = work:
```

a URL like "work:repo.git" or like "host.xz:/path/to/repo.git" will be rewritten in any context that takes a URL to be "git://git.host.xz/repo.git".

If you want to rewrite URLs for push only, you can create a configuration section of the form:

```
	[url "<actual-url-base>"]
		pushInsteadOf = <other-url-base>
```

For example, with this:

```
	[url "ssh://example.org/"]
		pushInsteadOf = git://example.org/
```

a URL like "git://example.org/path/to/repo.git" will be rewritten to "ssh://example.org/path/to/repo.git" for pushes, but pulls will still use the original URL.

## EXAMPLES

-

Clone from upstream:

```
$ git clone git://git.kernel.org/pub/scm/.../linux.git my-linux
$ cd my-linux
$ make
```

-

Make a local clone that borrows from the current directory, without checking things out:

```
$ git clone -l -s -n . ../copy
$ cd ../copy
$ git show-branch
```

-

Clone from upstream while borrowing from an existing local directory:

```
$ git clone --reference /git/linux.git \
	git://git.kernel.org/pub/scm/.../linux.git \
	my-linux
$ cd my-linux
```

-

Create a bare repository to publish your changes to the public:

```
$ git clone --bare -l /home/proj/.git /pub/scm/proj.git
```

-

Clone a local repository from a different user:

```
$ git clone --no-local /home/otheruser/proj.git /pub/scm/proj.git
```

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  init.templateDir

Specify the directory from which templates will be copied. (See the "TEMPLATE DIRECTORY" section of [git-init[1] ](/docs/git-init).)  init.defaultBranch

Allows overriding the default branch name e.g. when initializing a new repository.  init.defaultObjectFormat

Allows overriding the default object format for new repositories. See --object-format= in [git-init[1] ](/docs/git-init). Both the command line option and the GIT_DEFAULT_HASH environment variable take precedence over this config.  init.defaultRefFormat

Allows overriding the default ref storage format for new repositories. See --ref-format= in [git-init[1] ](/docs/git-init). Both the command line option and the GIT_DEFAULT_REF_FORMAT environment variable take precedence over this config.  init.defaultSubmodulePathConfig

A boolean that specifies if git init and git clone should automatically set extensions.submodulePathConfig to true. This allows all new repositories to automatically use the submodule path extension. Defaults to false when unset.  clone.defaultRemoteName

The name of the remote to create when cloning a repository. Defaults to origin. It can be overridden by passing the --origin command-line option.  clone.rejectShallow

Reject cloning a repository if it is a shallow one; this can be overridden by passing the --reject-shallow option on the command line.  clone.filterSubmodules

If a partial clone filter is provided (see --filter in [git-rev-list[1] ](/docs/git-rev-list)) and --recurse-submodules is used, also apply the filter to submodules.

## GIT

Part of the [git[1] ](/docs/git) suite

### clone
