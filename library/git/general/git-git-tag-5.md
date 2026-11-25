---
title: "git git-tag: FILES"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-tag
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-tag: FILES."
relates_to:
  - by-subject/git/general/git-git-tag.md
  - by-subject/git/general/git-git-tag-4.md
---

# git git-tag

> Source: https://git-scm.com/docs/git-tag · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-tag: FILES.

## FILES

  $GIT_DIR/TAG_EDITMSG

This file contains the message of an in-progress annotated tag. If git tag exits due to an error before creating an annotated tag then the tag message that has been provided by the user in an editor session will be available in this file, but may be overwritten by the next invocation of git tag.

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  tag.forceSignAnnotated

A boolean to specify whether annotated tags created should be GPG signed. If --annotate is specified on the command line, it takes precedence over this option.  tag.sort

This variable controls the sort ordering of tags when displayed by git-tag. Without the --sort=<value> option provided, the value of this variable will be used as the default.  tag.gpgSign

A boolean to specify whether all tags should be GPG signed. Use of this option when running in an automated script can result in a large number of tags being signed. It is therefore convenient to use an agent to avoid typing your GPG passphrase several times. Note that this option doesn’t affect tag signing behavior enabled by -u <keyid> or --local-user=<keyid> options.

## NOTES

When combining multiple --contains and --no-contains filters, only references that contain at least one of the --contains commits and contain none of the --no-contains commits are shown.

When combining multiple --merged and --no-merged filters, only references that are reachable from at least one of the --merged commits and from none of the --no-merged commits are shown.

## SEE ALSO

[git-check-ref-format[1] ](/docs/git-check-ref-format). [git-config[1] ](/docs/git-config).

## GIT

Part of the [git[1] ](/docs/git) suite

### tag
