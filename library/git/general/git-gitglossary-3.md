---
title: "git gitglossary: DESCRIPTION (cont. 4)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitglossary
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitglossary: DESCRIPTION (cont. 4)."
relates_to:
  - by-subject/git/general/git-gitglossary.md
  - by-subject/git/general/git-gitglossary-2.md
  - by-subject/git/general/git-gitglossary-4.md
---

# git gitglossary

> Source: https://git-scm.com/docs/gitglossary · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitglossary: DESCRIPTION (cont. 4).

## DESCRIPTION (cont. 4)

A fast-forward is a special type of merge where you have a revision and you are "merging" another branch's changes that happen to be a descendant of what you have. In such a case, you do not make a new merge commit but instead just update your branch to point at the same revision as the branch you are merging. This will happen frequently on a remote-tracking branch of a remote repository.  fetch

Fetching a branch means to get the branch’s head ref from a remote repository, to find out which objects are missing from the local object database, and to get them, too. See also [git-fetch[1] ](/docs/git-fetch).  file system

Linus Torvalds originally designed Git to be a user space file system, i.e. the infrastructure to hold files and directories. That ensured the efficiency and speed of Git.  Git archive

Synonym for repository (for arch people).  gitfile

A plain file .git at the root of a working tree that points at the directory that is the real repository. For proper use see [git-worktree[1] ](/docs/git-worktree) or [git-submodule[1] ](/docs/git-submodule). For syntax see [gitrepository-layout[5] ](/docs/gitrepository-layout).  grafts

Grafts enable two otherwise different lines of development to be joined together by recording fake ancestry information for commits. This way you can make Git pretend the set of parents a commit has is different from what was recorded when the commit was created. Configured via the .git/info/grafts file.

Note that the grafts mechanism is outdated and can lead to problems transferring objects between repositories; see [git-replace[1] ](/docs/git-replace) for a more flexible and robust system to do the same thing.   hash

In Git’s context, synonym for object name.  head

## DESCRIPTION (cont. 5)

A named reference to the commit at the tip of a branch. Heads are stored in a file in $GIT_DIR/refs/heads/ directory, except when using packed refs. (See [git-pack-refs[1] ](/docs/git-pack-refs).)  HEAD

The current branch. In more detail: Your working tree is normally derived from the state of the tree referred to by HEAD. HEAD is a reference to one of the heads in your repository, except when using a detached HEAD, in which case it directly references an arbitrary commit.  head ref

A synonym for head.  hook

During the normal execution of several Git commands, call-outs are made to optional scripts that allow a developer to add functionality or checking. Typically, the hooks allow for a command to be pre-verified and potentially aborted, and allow for a post-notification after the operation is done. The hook scripts are found in the $GIT_DIR/hooks/ directory, and are enabled by simply removing the .sample suffix from the filename. In earlier versions of Git you had to make them executable.  index

A collection of files with stat information, whose contents are stored as objects. The index is a stored version of your working tree. Truth be told, it can also contain a second, and even a third version of a working tree, which are used when merging. See "THE INDEX" in [gitdatamodel[7] ](/docs/gitdatamodel) for details.  index entry

The information regarding a particular file, stored in the index. An index entry can be unmerged, if a merge was started, but not yet finished (i.e. if the index contains multiple versions of that file).  master
