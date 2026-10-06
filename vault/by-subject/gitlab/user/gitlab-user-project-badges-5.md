---
title: "Badges: Delete a badge"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Badges: Delete a badge."
relates_to: ["gitlab-user-project-badges", "gitlab-user-project-badges-4"]
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Badges: Delete a badge.

## Delete a badge

To delete a badge in a project or group:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Badges**.
1. Next to the badge you want to delete, select **Delete** ({{< icon name="remove" >}}).
1. On the confirmation dialog, select **Delete badge**.

> [!note]
> Badges associated with a group can be edited or deleted only at the [group level](#group-badges).

## Placeholders

Both the URL a badge points to and the image URL can contain placeholders,
which are evaluated when displaying the badge.
The following placeholders are available:

- `%{project_path}`: Path of a project including the parent groups
- `%{project_title}`: Title of a project
- `%{project_name}`: Name of a project
- `%{project_id}`: Database ID associated with a project
- `%{project_namespace}`: Project namespace of a project
- `%{group_name}`: Group of a project
- `%{gitlab_server}`: Server of a project
- `%{gitlab_pages_domain}`: Domain hosting GitLab Pages
- `%{default_branch}`: Default branch name configured for a project's repository
- `%{commit_sha}`: ID of the most recent commit to the default branch of a
  project's repository
- `%{latest_tag}`: Latest tag added to the project's repository

> [!warning]
> Placeholders allow badges to expose otherwise-private information, such as the
> default branch or commit SHA when the project is configured to have a private
> repository. This behavior is intentional, as badges are intended to be used publicly. Avoid
> using these placeholders if the information is sensitive.

<!-- -->

> [!warning]
> Due to [issue 481729](https://gitlab.com/gitlab-org/gitlab/-/work_items/481729)
> `%{gitlab_server}` and `%{gitlab_pages_domain}` cannot be used to specify the
> hostname in the URL, but only for other parameters.
