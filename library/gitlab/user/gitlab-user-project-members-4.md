---
title: "Members of a project: Ensure removed users cannot invite themselves back"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Members of a project: Ensure removed users cannot invite themselves back."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members.md
  - by-subject/gitlab/user/gitlab-user-project-members-3.md
  - by-subject/gitlab/user/gitlab-user-project-members-5.md
---

# Members of a project

> Source: https://docs.gitlab.com/user/project/members · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Members of a project: Ensure removed users cannot invite themselves back.

## Ensure removed users cannot invite themselves back

Users with the Maintainer or Owner role could exploit a race condition that allows
them to rejoin groups or projects after an administrator removes them.

To avoid this problem, GitLab administrators can:

- Remove the malicious user session from the [GitLab Rails console](https://docs.gitlab.com/administration/operations/rails_console.md).
- Impersonate the malicious user to:
  - Remove the user from the project.
  - Log the user out of GitLab.
- Block the malicious user account.
- Remove the malicious user account.
- Change the password for the malicious user account.

## Filter and sort project members

You can filter and sort members in a project.

### Display direct members

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. In the Filter members box, select Membership = Direct.
1. Press <kbd>Enter</kbd>.

### Display indirect members

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. In the Filter members box, select Membership = Indirect.
1. Press <kbd>Enter</kbd>.

### Search for members in a project

To search for a project member:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. In the search box, enter the member's name, username, or email.
1. Press <kbd>Enter</kbd>.

### Sort members in a project

You can sort members in ascending or descending order by:

- Account name
- Access granted date
- Role the members have in the project
- User created date
- Last activity date
- Last sign-in date

To sort members:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. At the top of the member list, from the dropdown list, select the item you want to sort by.

## Request access to a project

GitLab users can request to become a member of a project.

1. In the top bar, select Search or go to.
1. In the upper right, select the vertical ellipsis and select Request Access.

An email is sent to the most recently active project Maintainers or Owners.
Up to ten project Maintainers or Owners are notified.
Any project Maintainer or Owner can approve or decline the request.
Project Maintainers cannot approve Owner role access requests.

If a project does not have any direct Owners or Maintainers, the most recently active Owners of the project's parent group receive the notification.

### Withdraw an access request to a project

You can withdraw an access request to a project before the request is approved.
To withdraw the access request:

1. In the top bar, select Search or go to.
1. Next to the project name, select Withdraw Access Request.

## Prevent users from requesting access to a project

You can prevent users from requesting access to a project.

Prerequisites:

- You must have the Owner role for the project.
- The project must be public.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand Visibility, project features, permissions.
1. Under Project visibility, ensure the Users can request access checkbox is not selected.
1. Select Save changes.

> [!note]
> Disabling the Allow users to request access setting prevents new access requests.
> Existing pending requests are not removed and can still be approved or denied.
