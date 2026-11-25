---
title: "git gitglossary: DESCRIPTION (cont. 12)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitglossary
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitglossary: DESCRIPTION (cont. 12)."
relates_to:
  - by-subject/git/general/git-gitglossary.md
  - by-subject/git/general/git-gitglossary-6.md
  - by-subject/git/general/git-gitglossary-8.md
---

# git gitglossary

> Source: https://git-scm.com/docs/gitglossary · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitglossary: DESCRIPTION (cont. 12).

## DESCRIPTION (cont. 12)

The ref namespace is hierarchical. Ref names must either start with refs/ or be located in the root of the hierarchy. For the latter, their name must follow these rules:

-

The name consists of only upper-case characters or underscores.
-

The name ends with "_HEAD" or is equal to "HEAD".

There are some irregular refs in the root of the hierarchy that do not match these rules. The following list is exhaustive and shall not be extended in the future:

-

AUTO_MERGE
-

BISECT_EXPECTED_REV
-

NOTES_MERGE_PARTIAL
-

NOTES_MERGE_REF
-

MERGE_AUTOSTASH

Different subhierarchies are used for different purposes. For example, the refs/heads/ hierarchy is used to represent local branches whereas the refs/tags/ hierarchy is used to represent local tags..

See also "REFERENCES" in [gitdatamodel[7] ](/docs/gitdatamodel).   reflog

A reflog shows the local "history" of a ref. In other words, it can tell you what the 3rd last revision in this repository was, and what was the current state in this repository, yesterday 9:14pm.

See "REFLOGS" in [gitdatamodel[7] ](/docs/gitdatamodel) for a short explanation of the format. See [git-reflog[1] ](/docs/git-reflog) for details.   refspec

A "refspec" is used by fetch and push to describe the mapping between remote ref and local ref. See [git-fetch[1] ](/docs/git-fetch) or [git-push[1] ](/docs/git-push) for details.  remote repository

A repository which is used to track the same project but resides somewhere else. To communicate with remotes, see fetch or push.  remote-tracking branch

## DESCRIPTION (cont. 13)

A ref that is used to follow changes from another repository. It typically looks like refs/remotes/foo/bar (indicating that it tracks a branch named bar in a remote named foo), and matches the right-hand-side of a configured fetch refspec. A remote-tracking branch should not contain direct modifications or have local commits made to it.  repository

A collection of refs together with an object database containing all objects which are reachable from the refs, possibly accompanied by meta data from one or more porcelains. A repository can share an object database with other repositories via alternates mechanism.  resolve

The action of fixing up manually what a failed automatic merge left behind.  revision

Synonym for commit (the noun).  rewind

To throw away part of the development, i.e. to assign the head to an earlier revision.  SCM

Source code management (tool).  SHA-1

"Secure Hash Algorithm 1"; a cryptographic hash function. In the context of Git used as a synonym for object name.  shallow clone

Mostly a synonym to shallow repository but the phrase makes it more explicit that it was created by running git clone --depth=... command.  shallow repository
