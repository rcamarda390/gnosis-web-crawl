---
title: "Members of a project: Prevent users from requesting access to a project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/members
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Members of a project: Prevent users from requesting access to a project."
relates_to: ["gitlab-user-project-members", "gitlab-user-project-members-4"]
---

# Members of a project

> Source: https://docs.gitlab.com/user/project/members · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Members of a project: Prevent users from requesting access to a project.

## Prevent users from requesting access to a project

You can prevent users from requesting access to a project.

Prerequisites:

- You must have the Owner role for the project.
- The project must be public.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Visibility, project features, permissions**.
1. Under **Project visibility**, ensure the **Users can request access** checkbox is not selected.
1. Select **Save changes**.

> [!note]
> Disabling the **Allow users to request access** setting prevents new access requests.
> Existing pending requests are not removed and can still be approved or denied.

## Membership and visibility rights

Depending on their membership type, members of groups or projects are granted different [visibility levels](../../public_access.md)
and rights into the group or project.

The following table lists the membership and visibility rights of project members.

| Action                                    | Direct project member | Inherited project member | Direct shared project member | Inherited shared project member |
|-------------------------------------------|-----------------------|--------------------------|------------------------------|---------------------------------|
| Generate boards                           | {{< yes >}}           | {{< yes >}}              | {{< yes >}}                  | {{< yes >}}                     |
| View issues of parent groups[^users-view-issues] | {{< yes >}}           | {{< yes >}}              | {{< yes >}}                  | {{< yes >}}                     |
| View labels of parent groups              | {{< yes >}}           | {{< yes >}}              | {{< yes >}}                  | {{< yes >}}                     |
| View milestones of parent groups          | {{< yes >}}           | {{< yes >}}              | {{< yes >}}                  | {{< yes >}}                     |
| Be shared into other groups               | {{< yes >}}           | {{< no >}}               | {{< no >}}                   | {{< no >}}                      |
| Be imported into other projects           | {{< yes >}}           | {{< no >}}               | {{< no >}}                   | {{< no >}}                      |
| Share the project with other members      | {{< yes >}}           | {{< yes >}}              | {{< yes >}}                  | {{< yes >}}                     |

[^users-view-issues]: Users can view only issues of projects they have access to.

The following table lists the membership and visibility rights of group members.

## Membership and visibility rights (cont. 1)

| Action                           | Direct group member | Inherited group member | Direct shared group member | Inherited shared group member |
|----------------------------------|---------------------|------------------------|----------------------------|-------------------------------|
| Generate boards                  | {{< yes >}}         | {{< yes >}}            | {{< yes >}}                | {{< yes >}}                   |
| View issues of parent groups     | {{< yes >}}         | {{< yes >}}            | {{< yes >}}                | {{< yes >}}                   |
| View labels of parent groups     | {{< yes >}}         | {{< yes >}}            | {{< yes >}}                | {{< yes >}}                   |
| View milestones of parent groups | {{< yes >}}         | {{< yes >}}            | {{< yes >}}                | {{< yes >}}                   |

In the following example, `User` is a:

- Direct member of `subgroup`.
- Inherited member of `subsubgroup`.
- Indirect member of `subgroup-2` and `subgroup-3`.
- Indirect inherited member of `subsubgroup-2` and `subsubgroup-3`.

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
