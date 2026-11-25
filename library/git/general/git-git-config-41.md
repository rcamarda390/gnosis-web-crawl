---
title: "git git-config: Variables (cont. 58)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-config
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-11-25"
task: "Use git git-config: Variables (cont. 58)."
relates_to:
  - by-subject/git/general/git-git-config.md
  - by-subject/git/general/git-git-config-40.md
  - by-subject/git/general/git-git-config-42.md
---

# git git-config

> Source: https://git-scm.com/docs/git-config · Verified against: git-scm.com docs Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use git git-config: Variables (cont. 58).

## Variables (cont. 58)

Specifies the maximal number of fetch operations to be run in parallel at a time (submodules, or remotes when the --multiple option of [git-fetch[1] ](/docs/git-fetch) is in effect).

A value of 0 will give some reasonable default. If unset, it defaults to 1.

For submodules, this setting can be overridden using the submodule.fetchJobs config setting.   fetch.writeCommitGraph

Set to true to write a commit-graph after every git fetch command that downloads a pack-file from a remote. Using the --split option, most executions will create a very small commit-graph file on top of the existing commit-graph file(s). Occasionally, these files will merge and the write may take longer. Having an updated commit-graph file helps performance of many Git commands, including git merge-base, git push -f, and git log --graph. Defaults to false.  fetch.bundleURI

This value stores a URI for downloading Git object data from a bundle URI before performing an incremental fetch from the origin Git server. This is similar to how the --bundle-uri option behaves in [git-clone[1] ](/docs/git-clone). git clone --bundle-uri will set the fetch.bundleURI value if the supplied bundle URI contains a bundle list that is organized for incremental fetches.

If you modify this value and your repository has a fetch.bundleCreationToken value, then remove that fetch.bundleCreationToken value before fetching from the new bundle URI.   fetch.bundleCreationToken

When using fetch.bundleURI to fetch incrementally from a bundle list that uses the "creationToken" heuristic, this config value stores the maximum creationToken value of the downloaded bundles. This value is used to prevent downloading bundles in the future if the advertised creationToken is not strictly larger than this value.

## Variables (cont. 59)

The creation token values are chosen by the provider serving the specific bundle URI. If you modify the URI at fetch.bundleURI, then be sure to remove the value for the fetch.bundleCreationToken value before fetching.   fetch.followRemoteHEAD

When fetching using a default refspec, this setting determines how to handle differences between a fetched remote’s HEAD and the local remotes/<name>/HEAD symbolic-ref. Its value is one of

  create

Create remotes/<name>/HEAD if a ref exists on the remote, but not locally. An existing symbolic-ref will not be touched. This is the default value.  warn

Display a warning if the remote advertises a different HEAD than what is set locally. Behaves like "create" if the local symbolic-ref doesn’t exist.  always

Silently update remotes/<name>/HEAD whenever the remote advertises a new value.  never

Never create or modify the remotes/<name>/HEAD symbolic-ref.       filter.<driver>.clean

The command which is used to convert the content of a worktree file to a blob upon checkin. See [gitattributes[5] ](/docs/gitattributes) for details.  filter.<driver>.smudge

The command which is used to convert the content of a blob object to a worktree file upon checkout. See [gitattributes[5] ](/docs/gitattributes) for details.  format.attach

Enable multipart/mixed attachments as the default for format-patch. The value can also be a double quoted string which will enable attachments as the default and set the value as the boundary. See the --attach option in [git-format-patch[1] ](/docs/git-format-patch). To countermand an earlier value, set it to an empty string.  format.from
