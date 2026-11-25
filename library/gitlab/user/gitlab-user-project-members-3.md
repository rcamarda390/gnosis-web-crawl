---
title: "Members of a project: View project members"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Members of a project: View project members."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members.md
  - by-subject/gitlab/user/gitlab-user-project-members-2.md
  - by-subject/gitlab/user/gitlab-user-project-members-4.md
---

# Members of a project

> Source: https://docs.gitlab.com/user/project/members · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Members of a project: View project members.

## View project members

To view members of a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.

A table displays the member's:

- Account name and username.
- Source of their membership.
  For transparency, GitLab displays all membership sources of project members.
  Members who have multiple membership sources are displayed and counted as separate members.
  For example, if a member has been added to the project both directly and through inheritance,
  the member is displayed twice in the Members table, with different sources,
  and is counted as two individual members of the project.
- Role in the project.
- Expiration date of their project membership.
- Activity related to their account.

### View users pending promotion

If [administrator approval for role promotions](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#turn-on-administrator-approval-for-role-promotions) is turned on, membership requests that promote existing users into a billable role require administrator approval.

To view users pending promotion:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. Select the Role promotions tab.

If the Role promotions tab is not displayed, the project has no pending promotions.

## Updating expiration and role

If a user is:

- A direct member of a project, the Expiration and Role fields can be updated directly on the project.
- An inherited, shared, or inherited shared member, the Expiration and Role fields must be updated on the group that the member originates from.

## Share a project with a group

Instead of adding users one by one, you can [share a project with an entire group](by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups.md).

## Import members from another project

You can import another project's direct members to your own project.
Imported project members retain the same permissions as the project you import them from.

> [!note]
> Only direct members of a project are imported. Inherited or shared members of a project are not imported.

Prerequisites:

- You must have the Maintainer or Owner role.

If the importing member's role for the target project is:

- Maintainer, then members with the Owner role for the source project are imported with the Maintainer role.
- Owner, then members with the Owner role for the source project are imported with the Owner role.

To import a project's members:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. Select Import from a project.
1. Select the project. You can view only the projects for which you're a maintainer.
1. Select Import project members.

If the import is successful, a success message is displayed.
To view the imported members on the Members tab, refresh the page.

## Remove a member from a project

If a user is:

- A direct member of a project, you can remove them directly from the project.
- An inherited member from a parent group, you can only remove them from the parent group itself.

Prerequisites:

- The Maintainer or Owner role when removing a member that does not have the Owner role.
- The Owner role when removing a member with the Owner role.

To remove a member from a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Members.
1. Next to the project member you want to remove, select Remove member.
1. Optional. On the confirmation dialog, select the
   Also unassign this user from related issues and merge requests checkbox.
1. To prevent leaks of sensitive information from private projects, verify the
   member has not forked the private repository or created webhooks. Existing forks continue to receive
   changes from the upstream project, and webhooks continue to receive updates. You might also want to configure your project
   to prevent projects in a group
   [from being forked outside their group](https://docs.gitlab.com/group/access_and_permissions.md#prevent-project-forking-outside-group).
1. Select Remove member.
