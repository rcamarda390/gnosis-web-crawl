---
title: "git gitworkflows: Patch workflow"
category: general
audience: agent
tags: ["git"]
source_url: https://git-scm.com/docs/gitworkflows
last_reviewed: 2026-11-25
verified_against: "git-scm.com docs Needs verification 2026-10-12"
task: "Use git gitworkflows: Patch workflow."
relates_to:
  - by-subject/git/general/git-gitworkflows.md
  - by-subject/git/general/git-gitworkflows-4.md
---

# git gitworkflows

> Source: https://git-scm.com/docs/gitworkflows · Verified against: git-scm.com docs Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use git gitworkflows: Patch workflow.

## Patch workflow

If you are a contributor that sends changes upstream in the form of emails, you should use topic branches as usual (see above). Then use [git-format-patch[1] ](/docs/git-format-patch) to generate the corresponding emails (highly recommended over manually formatting them because it makes the maintainer’s life easier).

Recipe: format-patch/am: Publishing branches/topics

-

git format-patch -M upstream..topic to turn them into preformatted patch files
-

git send-email --to=<recipient> <patches>

See the [git-format-patch[1] ](/docs/git-format-patch) and [git-send-email[1] ](/docs/git-send-email) manpages for further usage notes.

If the maintainer tells you that your patch no longer applies to the current upstream, you will have to rebase your topic (you cannot use a merge because you cannot format-patch merges):

Recipe: format-patch/am: Keeping topics up to date

git pull --rebase <URL> <branch>

You can then fix the conflicts during the rebase. Presumably you have not published your topic other than by mail, so rebasing it is not a problem.

If you receive such a patch series (as maintainer, or perhaps as a reader of the mailing list it was sent to), save the mails to files, create a new topic branch and use git am to import the commits:

Recipe: format-patch/am: Importing patches

git am < patch

One feature worth pointing out is the three-way merge, which can help if you get conflicts: git am -3 will use index information contained in patches to figure out the merge base. See [git-am[1] ](/docs/git-am) for other options.

## SEE ALSO

[gittutorial[7] ](/docs/gittutorial), [git-push[1] ](/docs/git-push), [git-pull[1] ](/docs/git-pull), [git-merge[1] ](/docs/git-merge), [git-rebase[1] ](/docs/git-rebase), [git-format-patch[1] ](/docs/git-format-patch), [git-send-email[1] ](/docs/git-send-email), [git-am[1] ](/docs/git-am)

## GIT

Part of the [git[1] ](/docs/git) suite

### gitworkflows
