---
title: "Sharing projects and groups: Setting up a group for collaboration"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members/sharing_projects_groups
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Sharing projects and groups: Setting up a group for collaboration."
relates_to: ["gitlab-user-project-members-sharing-projects-groups", "gitlab-user-project-members-sharing-projects-groups-5"]
---

# Sharing projects and groups

> Source: https://docs.gitlab.com/user/project/members/sharing_projects_groups · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Sharing projects and groups: Setting up a group for collaboration.

## Setting up a group for collaboration

If you intend to collaborate with external users on projects in your group, consider the following best practices:

- Structure your groups and subgroups logically based on organizational needs. Avoid creating unnecessary groups.
- If you have a lot of users to manage, consider organizing users in groups separate from the groups organizing projects. Share these user groups into the groups and projects they need access to.
- Carefully consider which groups you invite to your projects. Invite only groups that need access, to prevent oversharing and maintain security.
- When you invite a group:
  - Set the maximum role appropriately. It's better to assign the minimum permissions needed, instead of defaulting to the highest role.
  - Members from subgroups of the invited group do not gain access to the project. You might prefer to invite subgroups separately instead.
- Check the maximum role of users who belong to multiple groups with access to a project. To prevent unintended high permissions, you might want to change the users' roles.
- Periodically review group access to shared projects and update as appropriate. If a group no longer needs access to a project, remove it.
