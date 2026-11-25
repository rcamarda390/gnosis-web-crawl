---
title: "Badges: Add a custom badge image"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Badges: Add a custom badge image."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-badges.md
  - by-subject/gitlab/user/gitlab-user-project-badges-3.md
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Badges: Add a custom badge image.

## Add a custom badge image

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the project or group.
- You must have a valid URL that points directly to the desired image for the badge. If the image is in a GitLab repository, use the raw link to the image.

To add a custom badge with an image:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > General.
1. Expand Badges.
1. Under Name, enter the name for the badge.
1. Under Link, enter the URL that the badge should point to.
1. Under Badge image URL, enter the URL for your custom image. For example, to use an image from your repository:

   ```plaintext
   https://gitlab.example.com/<project_path>/-/raw/<default_branch>/custom-image.svg
   ```

1. Select Add badge.

To use custom images generated through a pipeline, see [accessing the latest job artifacts by URL](https://docs.gitlab.com/ci/jobs/job_artifacts.md#by-job-name-and-branch).

## Edit a badge

To edit a badge in a project or group:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > General.
1. Expand Badges.
1. Next to the badge you want to edit, select Edit .
1. Edit the Name, Link, or Badge image URL.
1. Select Save changes.

## Delete a badge

To delete a badge in a project or group:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > General.
1. Expand Badges.
1. Next to the badge you want to delete, select Delete .
1. On the confirmation dialog, select Delete badge.

> [!note]
> Badges associated with a group can be edited or deleted only at the group level.

## Placeholders

Both the URL a badge points to and the image URL can contain placeholders,
which are evaluated when displaying the badge.
The following placeholders are available:

- %{project_path}: Path of a project including the parent groups
- %{project_title}: Title of a project
- %{project_name}: Name of a project
- %{project_id}: Database ID associated with a project
- %{project_namespace}: Project namespace of a project
- %{group_name}: Group of a project
- %{gitlab_server}: Server of a project
- %{gitlab_pages_domain}: Domain hosting GitLab Pages
- %{default_branch}: Default branch name configured for a project's repository
- %{commit_sha}: ID of the most recent commit to the default branch of a
  project's repository
- %{latest_tag}: Latest tag added to the project's repository

> [!warning]
> Placeholders allow badges to expose otherwise-private information, such as the
> default branch or commit SHA when the project is configured to have a private
> repository. This behavior is intentional, as badges are intended to be used publicly. Avoid
> using these placeholders if the information is sensitive.

> [!warning]
> Due to [issue 481729](https://gitlab.com/gitlab-org/gitlab/-/work_items/481729)
> %{gitlab_server} and %{gitlab_pages_domain} cannot be used to specify the
> hostname in the URL, but only for other parameters.
