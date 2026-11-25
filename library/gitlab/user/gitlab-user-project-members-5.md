---
title: "Members of a project: Membership and visibility rights"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Members of a project: Membership and visibility rights."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-members.md
  - by-subject/gitlab/user/gitlab-user-project-members-4.md
---

# Members of a project

> Source: https://docs.gitlab.com/user/project/members · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Members of a project: Membership and visibility rights.

## Membership and visibility rights

Depending on their membership type, members of groups or projects are granted different [visibility levels](by-subject/gitlab/user/gitlab-user-public-access.md)
and rights into the group or project.

The following table lists the membership and visibility rights of project members.

| Action                                    | Direct project member | Inherited project member | Direct shared project member | Inherited shared project member |
|-------------------------------------------|-----------------------|--------------------------|------------------------------|---------------------------------|
| Generate boards | Yes | Yes | Yes | Yes |
| View issues of parent groups[^users-view-issues] | Yes | Yes | Yes | Yes |
| View labels of parent groups | Yes | Yes | Yes | Yes |
| View milestones of parent groups | Yes | Yes | Yes | Yes |
| Be shared into other groups | Yes | No | No | No |
| Be imported into other projects | Yes | No | No | No |
| Share the project with other members | Yes | Yes | Yes | Yes |

[^users-view-issues]: Users can view only issues of projects they have access to.

The following table lists the membership and visibility rights of group members.

| Action                           | Direct group member | Inherited group member | Direct shared group member | Inherited shared group member |
|----------------------------------|---------------------|------------------------|----------------------------|-------------------------------|
| Generate boards | Yes | Yes | Yes | Yes |
| View issues of parent groups | Yes | Yes | Yes | Yes |
| View labels of parent groups | Yes | Yes | Yes | Yes |
| View milestones of parent groups | Yes | Yes | Yes | Yes |

In the following example, User is a:

- Direct member of subgroup.
- Inherited member of subsubgroup.
- Indirect member of subgroup-2 and subgroup-3.
- Indirect inherited member of subsubgroup-2 and subsubgroup-3.

## Membership and visibility rights (cont. 1)

```mermaid
%%{init: { "fontFamily": "GitLab Sans" }}%%
graph TD
  accTitle: Diagram of group inheritance
  accDescr: User inheritance, both direct and indirect through subgroups

  root --> subgroup --> subsubgroup
  root-2 --> subgroup-2 --> subsubgroup-2
  root-3 --> subgroup-3 --> subsubgroup-3
  subgroup -. shared .-> subgroup-2 -. shared .-> subgroup-3

  User-. member .- subgroup

  class User user
```
