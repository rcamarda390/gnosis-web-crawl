---
title: "git git-clone: OPTIONS (cont. 1)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-clone
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-clone: OPTIONS (cont. 1)."
relates_to:
  - by-subject/git/general/git-git-clone.md
  - by-subject/git/general/git-git-clone-3.md
---

# git git-clone

> Source: https://git-scm.com/docs/git-clone · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-clone: OPTIONS (cont. 1).

## OPTIONS (cont. 1)

|    Note  |   this is a possibly dangerous operation; do not use it unless you understand what it does. If you clone your repository using this option and then delete branches (or use any other Git command that makes any existing commit unreferenced) in the source repository, some objects may become unreferenced (or dangling). These objects may be removed by normal Git operations (such as git commit) which automatically call git maintenance run --auto. (See [git-maintenance[1] ](/docs/git-maintenance).) If these objects are removed and were referenced by the cloned repository, then the cloned repository will become corrupt.  |

Note that running git repack without the --local option in a repository cloned with --shared will copy objects from the source repository into a pack in the cloned repository, removing the disk space savings of clone --shared. It is safe, however, to run git gc, which uses the --local option by default.

If you want to break the dependency of a repository cloned with --shared on its source repository, you can simply run git repack -a to copy all objects from the source repository into a pack in the cloned repository.   --reference=<repository>  --reference-if-able=<repository>

If the reference <repository> is on the local machine, automatically setup .git/objects/info/alternates to obtain objects from the reference <repository>. Using an already existing repository as an alternate will require fewer objects to be copied from the repository being cloned, reducing network and local storage costs. When using the --reference-if-able, a non existing directory is skipped with a warning instead of aborting the clone.

|    Note  |   see the NOTE for the --shared option, and also the --dissociate option.  |      --dissociate

## OPTIONS (cont. 2)

Borrow the objects from reference repositories specified with the --reference options only to reduce network transfer, and stop borrowing from them after a clone is made by making necessary local copies of borrowed objects. This option can also be used when cloning locally from a repository that already borrows objects from another repository—​the new repository will borrow objects from the same repository, and this option can be used to stop the borrowing.  -q  --quiet

Operate quietly. Progress is not reported to the standard error stream.  -v  --verbose

Run verbosely. Does not affect the reporting of progress status to the standard error stream.  --progress

Report progress status on the standard error stream by default when attached to a terminal, unless --quiet is specified. This flag forces progress status even if the standard error stream is not directed to a terminal.  --server-option=<option>

Transmit the given string to the server when communicating using protocol version 2. The given string must not contain a NUL or LF character. The server’s handling of server options, including unknown ones, is server-specific. When multiple --server-option=<option> are given, they are all sent to the other side in the order listed on the command line. When no --server-option=<option> is given from the command line, the values of configuration variable remote.<name>.serverOption are used instead.  -n  --no-checkout

Do not checkout HEAD after the clone is complete.  --no-reject-shallow  --reject-shallow

Fail if the source repository is a shallow repository. The clone.rejectShallow configuration variable can be used to specify the default.  --bare
