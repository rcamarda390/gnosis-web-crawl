---
title: "Objectives and key results (OKR): Convert an OKR to another item type"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/okrs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Objectives and key results (OKR): Convert an OKR to another item type."
relates_to:
  - by-subject/gitlab/user/gitlab-user-okrs.md
  - by-subject/gitlab/user/gitlab-user-okrs-3.md
  - by-subject/gitlab/user/gitlab-user-okrs-5.md
---

# Objectives and key results (OKR)

> Source: https://docs.gitlab.com/user/okrs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Objectives and key results (OKR): Convert an OKR to another item type.

## Convert an OKR to another item type

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/385131) in GitLab 17.8 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named work_items_beta. Disabled by default.
- [Moved](https://gitlab.com/gitlab-org/gitlab/-/issues/385131) [to the flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named okrs_mvc. For current flag state, see the top of this page.

Convert an objective or key result into another item type, such as:

- Issue
- Task
- Objective
- Key result

> [!warning]
> Changing the type might result in data loss if the target type does not support all fields from the original type.

Prerequisites:

- The OKR you want to convert must not have a parent item assigned.
- The OKR you want to convert must not have any child items.

To convert an OKR into another item type:

1. In the top bar, select and find your project.
1. In the left sidebar, select >, then select your issue to view it.
1. In the list, find your objective or key result and select it.
1. In the upper-right corner, select , then select.
1. Select the desired item type.
1. If all conditions are met, select.

Alternatively, you can use the [/type quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md), followed
by issue, task, objective, or key result in a comment.

## Copy objective or key result reference

To refer to an objective or key result elsewhere in GitLab, you can use its full URL or a short reference, which looks like
namespace/project-name#123, where namespace is either a group or a username.

To copy the objective or key result reference to your clipboard:

1. In the top bar, select and find your project.
1. In the left sidebar, select >, then select your objective or key result to view it.
1. In the upper-right corner, select the vertical ellipsis , then select.

You can now paste the reference into another description or comment.

Read more about objective or key result references in [GitLab-Flavored Markdown](by-subject/gitlab/user/gitlab-user-markdown.md).

## Copy objective or key result email address

You can create a comment in an objective or key result by sending an email.
Sending an email to this address creates a comment that contains the email body.

For more information about creating comments by sending an email and the necessary configuration, see
[Reply to a comment by sending email](by-subject/gitlab/user/gitlab-user-discussions.md).

To copy the objective's or key result's email address:

1. In the top bar, select and find your project.
1. In the left sidebar, select >, then select your objective to view it.
1. In the upper-right corner, select the vertical ellipsis , then select Copy objective email address or Copy key result email address.

## Close an OKR

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

When an OKR is achieved, you can close it.
The OKR is marked as closed but is not deleted.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To close an OKR:

1. Open the objective that you want to edit.
1. In the upper-right corner, select , then select Close objective or Close key result.

You can reopen a closed OKR the same way.

## Child objectives and key results

In GitLab, objectives are similar to key results.
In your workflow, use key results to measure the goal described in the objective.

You can add child objectives to a total of 9 levels. An objective can have up to 100 child OKRs.
Key results are children of objectives and cannot have children items themselves.

Child objectives and key results are available in the section
below an objective's description.
