---
title: "git git-stash: OPTIONS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-stash
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-stash: OPTIONS."
relates_to:
  - by-subject/git/general/git-git-stash.md
  - by-subject/git/general/git-git-stash-2.md
  - by-subject/git/general/git-git-stash-4.md
---

# git git-stash

> Source: https://git-scm.com/docs/git-stash · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-stash: OPTIONS.

## OPTIONS

  -a  --all

This option is only valid for push and save commands.

All ignored and untracked files are also stashed and then cleaned up with git clean.   -u  --include-untracked  --no-include-untracked

When used with the push and save commands, all untracked files are also stashed and then cleaned up with git clean.

When used with the show command, show the untracked files in the stash entry as part of the diff.   --only-untracked

This option is only valid for the show command.

Show only the untracked files in the stash entry as part of the diff.   --index

This option is only valid for pop and apply commands.

Tries to reinstate not only the working tree’s changes, but also the index’s ones. However, this can fail, when you have conflicts (which are stored in the index, where you therefore can no longer apply the changes as they were originally).   --label-ours=<label>  --label-theirs=<label>  --label-base=<label>

These options are only valid for the apply command.

Use the given labels in conflict markers instead of the default "Updated upstream", "Stashed changes", and "Stash base". --label-base only has an effect with merge.conflictStyle=diff3.   -k  --keep-index  --no-keep-index

This option is only valid for push and save commands.

All changes already added to the index are left intact.   -p  --patch

This option is only valid for push and save commands.

Interactively select hunks from the diff between HEAD and the working tree to be stashed. The stash entry is constructed such that its index state is the same as the index state of your repository, and its worktree contains only the changes you selected interactively. The selected changes are then rolled back from your worktree. See the “Interactive Mode” section of [git-add[1] ](/docs/git-add) to learn how to operate the --patch mode.

The --patch option implies --keep-index. You can use --no-keep-index to override this.   -U<n>  --unified=<n>

## OPTIONS (cont. 1)

Generate diffs with <n> lines of context. The number of context lines defaults to diff.context or 3 if the configuration variable is unset. (-U without <n> is silently accepted as a synonym for -p due to a historical accident).  --inter-hunk-context=<n>

Show the context between diff hunks, up to the specified <number> of lines, thereby fusing hunks that are close to each other. Defaults to diff.interHunkContext or 0 if the config option is unset.  -S  --staged

This option is only valid for push and save commands.

Stash only the changes that are currently staged. This is similar to basic git commit except the state is committed to the stash instead of current branch.

The --patch option has priority over this one.   --pathspec-from-file=<file>

This option is only valid for push command.

Pathspec is passed in <file> instead of commandline args. If <file> is exactly - then standard input is used. Pathspec elements are separated by LF or CR/LF. Pathspec elements can be quoted as explained for the configuration variable core.quotePath (see [git-config[1] ](/docs/git-config)). See also --pathspec-file-nul and global --literal-pathspecs.   --pathspec-file-nul

This option is only valid for push command.

Only meaningful with --pathspec-from-file. Pathspec elements are separated with NUL character and all other characters are taken literally (including newlines and quotes).   -q  --quiet

This option is only valid for apply, drop, pop, push, save, store commands.

Quiet, suppress feedback messages.   --print

This option is only valid for the export command.

Create the chain of commits representing the exported stashes without storing it anywhere in the ref namespace and print the object ID to standard output. This is designed for scripts.   --to-ref

This option is only valid for the export command.

Create the chain of commits representing the exported stashes and store it to the specified ref.   --

This option is only valid for push command.
