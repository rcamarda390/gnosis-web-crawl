---
title: "git git-add: EDITING PATCHES (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-add
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-add: EDITING PATCHES (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-add.md
  - by-subject/git/general/git-git-add-4.md
---

# git git-add

> Source: https://git-scm.com/docs/git-add · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-add: EDITING PATCHES (cont. 1).

## EDITING PATCHES (cont. 1)

One can also modify context lines by staging them for removal (by converting " " to "-") and adding a "+" line with the new content. Similarly, one can modify "+" lines for existing additions or modifications. In all cases, the new modification will appear reverted in the working tree.  new content

You may also add new content that does not exist in the patch; simply add new lines, each starting with "+". The addition will appear reverted in the working tree.

There are also several operations which should be avoided entirely, as they will make the patch impossible to apply:

-

adding context (" ") or removal ("-") lines
-

deleting context or removal lines
-

modifying the contents of context or removal lines

## CONFIGURATION

Everything below this line in this section is selectively included from the [git-config[1] ](/docs/git-config) documentation. The content is the same as what’s found there:

  add.ignoreErrors  add.ignore-errors (deprecated)

Tells git add to continue adding files when some files cannot be added due to indexing errors. Equivalent to the --ignore-errors option. add.ignore-errors is deprecated, as it does not follow the usual naming convention for configuration variables.

## SEE ALSO

[git-status[1] ](/docs/git-status) [git-rm[1] ](/docs/git-rm) [git-reset[1] ](/docs/git-reset) [git-mv[1] ](/docs/git-mv) [git-commit[1] ](/docs/git-commit) [git-update-index[1] ](/docs/git-update-index)

## GIT

Part of the [git[1] ](/docs/git) suite

### add
