---
title: "git gitglossary: DESCRIPTION (cont. 14)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitglossary
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitglossary: DESCRIPTION (cont. 14)."
relates_to:
  - by-subject/git/general/git-gitglossary.md
  - by-subject/git/general/git-gitglossary-7.md
  - by-subject/git/general/git-gitglossary-9.md
---

# git gitglossary

> Source: https://git-scm.com/docs/gitglossary · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitglossary: DESCRIPTION (cont. 14).

## DESCRIPTION (cont. 14)

A shallow repository has an incomplete history some of whose commits have parents cauterized away (in other words, Git is told to pretend that these commits do not have the parents, even though they are recorded in the commit object). This is sometimes useful when you are interested only in the recent history of a project even though the real history recorded in the upstream is much larger. A shallow repository is created by giving the --depth option to [git-clone[1] ](/docs/git-clone), and its history can be later deepened with [git-fetch[1] ](/docs/git-fetch).  stash entry

An object used to temporarily store the contents of a dirty working directory and the index for future reuse.  submodule

A repository that holds the history of a separate project inside another repository (the latter of which is called superproject).  superproject

A repository that references repositories of other projects in its working tree as submodules. The superproject knows about the names of (but does not hold copies of) commit objects of the contained submodules.  symref

Symbolic reference: instead of containing the SHA-1 id itself, it is of the format ref: refs/some/thing and when referenced, it recursively dereferences to this reference. HEAD is a prime example of a symref. Symbolic references are manipulated with the [git-symbolic-ref[1] ](/docs/git-symbolic-ref) command.  tag

## DESCRIPTION (cont. 15)

A ref under refs/tags/ namespace that points to an object of an arbitrary type (typically a tag points to either a tag or a commit object). In contrast to a head, a tag is not updated by the commit command. A Git tag has nothing to do with a Lisp tag (which would be called an object type in Git’s context). A tag is most typically used to mark a particular point in the commit ancestry chain.  tag object

An object containing a ref pointing to another object, which can contain a message just like a commit object. It can also contain a (PGP) signature, in which case it is called a "signed tag object".  topic branch

A regular Git branch that is used by a developer to identify a conceptual line of development. Since branches are very easy and inexpensive, it is often desirable to have several small branches that each contain very well defined concepts or small incremental yet related changes.  trailer

Key-value metadata. Trailers are optionally found at the end of a commit message. Might be called "footers" or "tags" in other communities. See [git-interpret-trailers[1] ](/docs/git-interpret-trailers).  tree

Either a working tree, or a tree object together with the dependent blob and tree objects (i.e. a stored representation of a working tree).  tree object

An object containing a list of file names and modes along with refs to the associated blob and/or tree objects. A tree is equivalent to a directory.  tree-ish (also treeish)
