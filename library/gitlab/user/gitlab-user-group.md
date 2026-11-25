---
title: "Groups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Groups."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-2.md
---

# Groups

> Source: https://docs.gitlab.com/user/group · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Groups.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

In GitLab, you use groups to manage one or more related projects at the same time.

You can use groups to communicate with all group members and manage permissions for your projects.
If someone has access to the group, they get access to all the projects in the group.

You can also view all of the issues and merge requests for the projects in the group,
and analytics about the group's activity.

For larger organizations, you can also create [subgroups](https://docs.gitlab.com/user/subgroups/_index.md).

For more information about creating and managing your groups, see [Manage groups](https://docs.gitlab.com/user/manage.md).

## Group hierarchy

Groups are organized in a tree structure:

- A top-level group is a group created at the "root" of the organization. An organization can have one or more top-level groups. A top-level group can contain one or more subgroups.
- A parent group is a group that contains one or more subgroups.
- A subgroup is a group that is part of another group.

For example, in the following diagram:

- The organization has four groups: one top-level group (T), which contains one subgroup (G), and two subgroups within G (A and B).
- T is a top-level group and the parent group of G.
- G is a subgroup (child) of T and the parent group of A and B.
- A and B are subgroups (children) of G.

```mermaid
%%{init: { "fontFamily": "GitLab Sans", 'theme':'neutral' }}%%
flowchart TD
  accTitle: Group hierarchy
  accDescr: Example of a group hierarchy in an organization

  subgraph Organization
    T[Group T] --> G[Group G]
    G --> A[Group A]
    G --> B[Group B]
end
```

## Group structure

The way to set up a group depends on your use cases, team size, and access requirements.
The following table describes the most common models of structuring groups.

| Model | Structure | Use cases |
| ----- | --------- | --------- |
| Simple | One group for all your projects. | Work in a small team or on specific solutions (for example, a marketing website) that require seamless collaboration and access to resources. |
| Team | Different groups or subgroups for different types of teams (for example, product and engineering). | Work in a large organization where some teams work autonomously or require centralized resources and limited access from external team members. |
| Client | One group for each client. | Provide custom solutions for multiple clients that require different resources and access levels. |
| Functionality | One group or subgroup for one type of functionality (for example, AI/ML). | Develop complex products where one functionality requires specific resources and collaboration of subject-matter experts. |

> [!note]
> On GitLab Self-Managed, if you want to see an overview of your entire organization, you should create one top-level group.
> For more information about efforts to create an organization view of all groups,
> [see epic 9265](https://gitlab.com/groups/gitlab-org/-/work_items/9265).
> A top-level group offers insights in your entire organization through a complete
> [Security Dashboard and Center](https://docs.gitlab.com/application_security/security_dashboard/_index.md),
> [Vulnerability report](https://docs.gitlab.com/application_security/vulnerability_report/_index.md),
> [compliance center](https://docs.gitlab.com/compliance/compliance_center/_index.md), and
> [value stream analytics](by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md).
