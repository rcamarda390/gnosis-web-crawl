---
title: "Objectives and key results (OKR)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/okrs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Objectives and key results (OKR)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-okrs-2.md
---

# Objectives and key results (OKR)

> Source: https://docs.gitlab.com/user/okrs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Objectives and key results (OKR).

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/103355) in GitLab 15.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named okrs_mvc. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

[Objectives and key results](https://en.wikipedia.org/wiki/OKR) (OKRs) are a framework for setting
and tracking goals that are aligned with your organization's overall strategy and vision.

The objective and the key result in GitLab share many features. In the documentation, the term
OKRs refers to both objectives and key results.

OKRs are a type of work item, a step towards [default issue types](https://gitlab.com/gitlab-org/gitlab/-/issues/323404)
in GitLab.
For the roadmap of migrating [issues](https://docs.gitlab.com/user/project/issues/_index.md) and [epics](https://docs.gitlab.com/user/group/epics/_index.md)
to work items and adding custom work item types, see
[epic 6033](https://gitlab.com/groups/gitlab-org/-/work_items/6033) or the
[Plan direction page](https://about.gitlab.com/direction/plan/).

## Designing effective OKRs

Use objectives and key results to align your workforce towards common goals and track the progress.
Set a big goal with an objective and use child objectives and key results
to measure the big goal's completion.

Objectives are aspirational goals to be achieved and define what you're aiming to do.
They show how an individual's, team's, or department's work impacts overall direction of the
organization by connecting their work to overall company strategy.

Key results are measures of progress against aligned objectives. They express
how you know if you have reached your goal (objective).
By achieving a specific outcome (key result), you create progress for the linked objective.

To know if your OKR makes sense, you can use this sentence:

> I/we will accomplish (objective) by (date) through attaining and achieving the following metrics (key results).

To learn how to create better OKRs and how we use them at GitLab, see the
[Objectives and Key Results handbook page](https://handbook.gitlab.com/handbook/company/okrs/).

## Create an objective

To create an objective:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. In the upper-right corner, select.
1. For, select Objective.
1. Enter the objective title.
1. Select Create objective.

To create a key result, add it as a child to an existing objective.

## View an objective

To view an objective:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. [Filter the list of work items](https://docs.gitlab.com/user/project/issues/managing_issues.md#filter-the-list-of-issues)
   for Type = Objective.
1. Select the title of an objective from the list.

## View a key result

To view a key result:

1. In the top bar, select and find your project.
1. In the left sidebar, select >.
1. [Filter the list of work items](https://docs.gitlab.com/user/project/issues/managing_issues.md#filter-the-list-of-issues)
   for Type = Key Result.
1. Select the title of a key result from the list.

Alternatively, you can access a key result from the section in
its parent's objective.

## Edit title and description

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To edit an OKR:

1. Open the objective or key result that you want to edit.
1. Optional. To edit the title, select it, make your changes, and select any area outside the title
   text box.
1. Optional. To edit the description, select the edit icon , make your changes, and
   select.
