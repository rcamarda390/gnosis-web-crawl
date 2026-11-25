---
title: "git git-push"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-push
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-push."
relates_to:
  - by-subject/git/general/git-git-push-2.md
---

# git git-push

> Source: https://git-scm.com/docs/git-push · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-push.

## NAME

git-push - Update remote refs along with associated objects

## SYNOPSIS

```
git push [--all | --branches | --mirror | --tags] [--follow-tags] [--atomic] [-n | --dry-run] [--receive-pack=<git-receive-pack>]
	 [--repo=<repository>] [-f | --force] [-d | --delete] [--prune] [-q | --quiet] [-v | --verbose]
	 [-u | --set-upstream] [-o <string> | --push-option=<string>]
	 [--[no-]signed | --signed=(true|false|if-asked)]
	 [--force-with-lease[=<refname>[:<expect>]] [--force-if-includes]]
	 [--no-verify] [<repository> [<refspec>…​]]
```

## DESCRIPTION

Updates one or more branches, tags, or other references in one or more remote repositories from your local repository, and sends all necessary data that isn’t already on the remote.

The simplest way to push is git push <remote> <branch>. git push origin main will push the local main branch to the main branch on the remote named origin.

You can also push to multiple remotes at once by using a remote group. A remote group is a named list of remotes configured via remotes.<name> in your git config:

```
$ git config remotes.all-remotes "origin gitlab backup"
```

Then git push all-remotes will push to origin, gitlab, and backup in turn, as if you had run git push against each one individually. Each remote is pushed independently using its own push mapping configuration. There is a remotes.<group> entry in the configuration file. (See [git-config[1] ](/docs/git-config)).

The <repository> argument defaults to the upstream for the current branch, or origin if there’s no configured upstream.

To decide which branches, tags, or other refs to push, Git uses (in order of precedence):

1.

The <refspec> argument(s) (for example main in git push origin main) or the --all, --mirror, or --tags options
1.

The remote.<name>.push configuration for the repository being pushed to
1.

The push.default configuration. The default is push.default=simple, which will push to a branch with the same name as the current branch. See the CONFIGURATION section below for more on push.default.

git push may fail if you haven’t set an upstream for the current branch, depending on what push.default is set to. See the UPSTREAM BRANCHES section below for more on how to set and use upstreams.

You can make interesting things happen to a repository every time you push into it, by setting up hooks there. See documentation for [git-receive-pack[1] ](/docs/git-receive-pack).
