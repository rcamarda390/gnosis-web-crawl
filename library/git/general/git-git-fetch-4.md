---
title: "git git-fetch: OPTIONS (cont. 5)"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/git-fetch
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git git-fetch: OPTIONS (cont. 5)."
relates_to:
  - by-subject/git/general/git-git-fetch.md
  - by-subject/git/general/git-git-fetch-3.md
  - by-subject/git/general/git-git-fetch-5.md
---

# git git-fetch

> Source: https://git-scm.com/docs/git-fetch · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git git-fetch: OPTIONS (cont. 5).

## OPTIONS (cont. 5)

Fetch all tags from the remote (i.e., fetch remote tags refs/tags/* into local tags with the same name), in addition to whatever else would otherwise be fetched. Using this option alone does not subject tags to pruning, even if --prune is used (though tags may be pruned anyway if they are also the destination of an explicit refspec; see --prune).  --recurse-submodules[=(yes|on-demand|no)]

Control if and under what conditions new commits of submodules should be fetched too. When recursing through submodules, git fetch always attempts to fetch "changed" submodules, that is, a submodule that has commits that are referenced by a newly fetched superproject commit but are missing in the local submodule clone. A changed submodule can be fetched as long as it is present locally e.g. in $GIT_DIR/modules/ (see [gitsubmodules[7] ](/docs/gitsubmodules)); if the upstream adds a new submodule, that submodule cannot be fetched until it is cloned e.g. by git submodule update.

When set to on-demand, only changed submodules are fetched. When set to yes, all populated submodules are fetched and submodules that are both unpopulated and changed are fetched. When set to no, submodules are never fetched.

When unspecified, this uses the value of fetch.recurseSubmodules if it is set (see [git-config[1] ](/docs/git-config)), defaulting to on-demand if unset. When this option is used without any value, it defaults to yes.   -j <n>  --jobs=<n>

Parallelize all forms of fetching up to <n> jobs at a time.

A value of 0 will use some reasonable default.

If the --multiple option was specified, the different remotes will be fetched in parallel. If multiple submodules are fetched, they will be fetched in parallel. To control them independently, use the config settings fetch.parallel and submodule.fetchJobs (see [git-config[1] ](/docs/git-config)).

## OPTIONS (cont. 6)

Typically, parallel recursive and multi-remote fetches will be faster. By default fetches are performed sequentially, not in parallel.   --no-recurse-submodules

Disable recursive fetching of submodules (this has the same effect as using the --recurse-submodules=no option).  --set-upstream

If the remote is fetched successfully, add upstream (tracking) reference, used by argument-less [git-pull[1] ](/docs/git-pull) and other commands. For more information, see branch.<name>.merge and branch.<name>.remote in [git-config[1] ](/docs/git-config).  --submodule-prefix=<path>

Prepend <path> to paths printed in informative messages such as "Fetching submodule foo". This option is used internally when recursing over submodules.  --recurse-submodules-default=(yes|on-demand)

This option is used internally to temporarily provide a non-negative default value for the --recurse-submodules option. All other methods of configuring fetch’s submodule recursion (such as settings in [gitmodules[5] ](/docs/gitmodules) and [git-config[1] ](/docs/git-config)) override this option, as does specifying --[no-]recurse-submodules directly.  -u  --update-head-ok

By default git fetch refuses to update the head which corresponds to the current branch. This flag disables the check. This is purely for the internal use for git pull to communicate with git fetch, and unless you are implementing your own Porcelain you are not supposed to use it.  --upload-pack <upload-pack>

When given, and the repository to fetch from is handled by git fetch-pack, --exec=<upload-pack> is passed to the command to specify non-default path for the command run on the other end.  -q  --quiet

Pass --quiet to git-fetch-pack and silence any other internally used git commands. Progress is not reported to the standard error stream.  -v  --verbose

Be verbose.  --progress
