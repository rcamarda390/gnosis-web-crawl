---
title: "git gitworkflows: DISTRIBUTED WORKFLOWS"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitworkflows
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitworkflows: DISTRIBUTED WORKFLOWS."
relates_to:
  - by-subject/git/general/git-gitworkflows.md
  - by-subject/git/general/git-gitworkflows-3.md
  - by-subject/git/general/git-gitworkflows-5.md
---

# git gitworkflows

> Source: https://git-scm.com/docs/gitworkflows · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitworkflows: DISTRIBUTED WORKFLOWS.

## DISTRIBUTED WORKFLOWS

After the last section, you should know how to manage topics. In general, you will not be the only person working on the project, so you will have to share your work.

Roughly speaking, there are two important workflows: merge and patch. The important difference is that the merge workflow can propagate full history, including merges, while patches cannot. Both workflows can be used in parallel: in git.git, only subsystem maintainers use the merge workflow, while everyone else sends patches.

Note that the maintainer(s) may impose restrictions, such as "Signed-off-by" requirements, that all commits/patches submitted for inclusion must adhere to. Consult your project’s documentation for more information.

## Merge workflow

The merge workflow works by copying branches between upstream and downstream. Upstream can merge contributions into the official history; downstream base their work on the official history.

There are three main tools that can be used for this:

-

[git-push[1] ](/docs/git-push) copies your branches to a remote repository, usually to one that can be read by all involved parties;
-

[git-fetch[1] ](/docs/git-fetch) that copies remote branches to your repository; and
-

[git-pull[1] ](/docs/git-pull) that does fetch and merge in one go.

Note the last point. Do not use git pull unless you actually want to merge the remote branch.

Getting changes out is easy:

Recipe: Push/pull: Publishing branches/topics

git push <remote> <branch> and tell everyone where they can fetch from.

You will still have to tell people by other means, such as mail. (Git provides the [git-request-pull[1] ](/docs/git-request-pull) to send preformatted pull requests to upstream maintainers to simplify this task.)

If you just want to get the newest copies of the integration branches, staying up to date is easy too:

Recipe: Push/pull: Staying up to date

Use git fetch <remote> or git remote update to stay up to date.

Then simply fork your topic branches from the stable remotes as explained earlier.

If you are a maintainer and would like to merge other people’s topic branches to the integration branches, they will typically send a request to do so by mail. Such a request looks like

```
Please pull from
    <URL> <branch>
```

In that case, git pull can do the fetch and merge in one go, as follows.

Recipe: Push/pull: Merging remote topics

git pull <URL> <branch>

Occasionally, the maintainer may get merge conflicts when they try to pull changes from downstream. In this case, they can ask downstream to do the merge and resolve the conflicts themselves (perhaps they will know better how to resolve them). It is one of the rare cases where downstream should merge from upstream.
