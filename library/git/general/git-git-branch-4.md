---
title: "git git-branch: OPTIONS (cont. 3)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-branch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-branch: OPTIONS (cont. 3)."
relates_to:
  - by-subject/git/general/git-git-branch.md
  - by-subject/git/general/git-git-branch-3.md
  - by-subject/git/general/git-git-branch-5.md
---

# git git-branch

> Source: https://git-scm.com/docs/git-branch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-branch: OPTIONS (cont. 3).

## OPTIONS (cont. 3)

When creating a new branch, set up branch.<name>.remote and branch.<name>.merge configuration entries to set "upstream" tracking configuration for the new branch. This configuration will tell git to show the relationship between the two branches in git status and git branch -v. Furthermore, it directs git pull without arguments to pull from the upstream when the new branch is checked out.

The exact upstream branch is chosen depending on the optional argument: -t, --track, or --track=direct means to use the start-point branch itself as the upstream; --track=inherit means to copy the upstream configuration of the start-point branch.

The branch.autoSetupMerge configuration variable specifies how git switch, git checkout and git branch should behave when neither --track nor --no-track are specified:

The default option, true, behaves as though --track=direct were given whenever the start-point is a remote-tracking branch. false behaves as if --no-track were given. always behaves as though --track=direct were given. inherit behaves as though --track=inherit were given. simple behaves as though --track=direct were given only when the <start-point> is a remote-tracking branch and the new branch has the same name as the remote branch.

See [git-pull[1] ](/docs/git-pull) and [git-config[1] ](/docs/git-config) for additional discussion on how the branch.<name>.remote and branch.<name>.merge options are used.   --no-track

Do not set up "upstream" configuration, even if the branch.autoSetupMerge configuration variable is set.  --recurse-submodules

THIS OPTION IS EXPERIMENTAL! Cause the current command to recurse into submodules if submodule.propagateBranches is enabled. See submodule.propagateBranches in [git-config[1] ](/docs/git-config). Currently, only branch creation is supported.

## OPTIONS (cont. 4)

When used in branch creation, a new branch <branch-name> will be created in the superproject and all of the submodules in the superproject’s <start-point>. In submodules, the branch will point to the submodule commit in the superproject’s <start-point> but the branch’s tracking information will be set up based on the submodule’s branches and remotes e.g. git branch --recurse-submodules topic origin/main will create the submodule branch "topic" that points to the submodule commit in the superproject’s "origin/main", but tracks the submodule’s "origin/main".   --set-upstream

As this option had confusing syntax, it is no longer supported. Please use --track or --set-upstream-to instead.  -u <upstream>  --set-upstream-to=<upstream>

Set up <branch-name>'s tracking information so <upstream> is considered <branch-name>'s upstream branch. If no <branch-name> is specified, then it defaults to the current branch.  --unset-upstream

Remove the upstream information for <branch-name>. If no branch is specified it defaults to the current branch.  --edit-description

Open an editor and edit the text to explain what the branch is for, to be used by various other commands (e.g. format-patch, request-pull, and merge (if enabled)). Multi-line explanations may be used.  --contains [<commit>]

Only list branches which contain <commit> (HEAD if not specified). Implies --list.  --no-contains [<commit>]

Only list branches which don’t contain <commit> (HEAD if not specified). Implies --list.  --merged [<commit>]

Only list branches whose tips are reachable from <commit> (HEAD if not specified). Implies --list.  --no-merged [<commit>]

Only list branches whose tips are not reachable from <commit> (HEAD if not specified). Implies --list.  --forked <branch>
