---
title: "Objectives and key results (OKR): Set an objective as a parent"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/okrs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Objectives and key results (OKR): Set an objective as a parent."
relates_to:
  - by-subject/gitlab/user/gitlab-user-okrs.md
  - by-subject/gitlab/user/gitlab-user-okrs-5.md
  - by-subject/gitlab/user/gitlab-user-okrs-7.md
---

# Objectives and key results (OKR)

> Source: https://docs.gitlab.com/user/okrs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Objectives and key results (OKR): Set an objective as a parent.

## Set an objective as a parent

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- The parent objective and child OKR must belong to the same project.

To set an objective as a parent of an OKR:

1. Open the objective or key result that you want to edit.
1. Next to, from the dropdown list, select the parent to add.
1. Select any area outside the dropdown list.

To remove the parent of the objective or key result,
next to, select the dropdown list and then select.

## Confidential OKRs

Confidential OKRs are OKRs visible only to members of a project with
sufficient permissions.
You can use confidential OKRs to keep security vulnerabilities private or prevent surprises from
leaking out.

## Make an OKR confidential

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

By default, OKRs are public.
You can make an OKR confidential when you create or edit it.

#### In a new OKR

When you create a new objective, a checkbox right below the text area is available to mark the
OKR as confidential.

Select that checkbox and then select Create objective or Create key result to create the OKR.

#### In an existing OKR

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.
- A confidential objective can have only confidential
  child objectives or key results:
  - To make an objective confidential: If it has any child objectives or key results, you must first
    make all of them confidential or remove them.
  - To make an objective non-confidential: If it has any child objectives or key results, you must
    first make all of them non-confidential or remove them.
  - To add child objectives or key results to a confidential objective, you must first make them
    confidential.

To change the confidentiality of an existing OKR:

1. Open the objective or key result.
1. In the upper-right corner, select the vertical ellipsis .
1. Select or.

## Who can see confidential OKRs

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

When an OKR is made confidential, only users with the Planner, Reporter, Developer, Maintainer, or Owner role for the project have
access to the OKR.
Users with Guest or [Minimal](https://docs.gitlab.com/user/permissions.md#users-with-minimal-access) roles can't access
the OKR even if they were actively participating before the change.

However, a user with the Guest role can create confidential OKRs, but can only view the ones
that they created themselves.

Users with the Guest role or non-members can read the confidential OKR if they are assigned to the OKR.
When a Guest user or non-member is unassigned from a confidential OKR, they can no longer view it.

Confidential OKRs are hidden in search results for users without the necessary permissions.

## Confidential OKR indicators

Confidential OKRs are visually different from regular OKRs in a few ways.
Wherever OKRs are listed, you can see the confidential icon
next to the OKRs that are marked as confidential.

If you don't have enough permissions,
you cannot see confidential OKRs at all.

Likewise, while inside the OKR, you can see the confidential icon right next to
the breadcrumbs.

Every change from regular to confidential and vice versa, is indicated by a
system note in the OKR's comments, for example:

- Jo Garcia made the issue confidential 5 minutes ago
- Jo Garcia made the issue visible to everyone just now
