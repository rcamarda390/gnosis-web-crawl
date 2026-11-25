---
title: "Manage projects: Add a project avatar"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: Add a project avatar."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-3.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-5.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: Add a project avatar.

## Add a project avatar

Add a project avatar to help visually identify your project. If you do not add an avatar, GitLab displays the first letter of your project name as the default project avatar.

To add a project avatar, use one of the following methods:

- Add a logo to your repository.
- Upload an avatar in your project settings.

#### Add a logo to your repository

If you haven't uploaded an avatar to your project settings, GitLab looks for a file named logo in your repository to use as the default project avatar.

Prerequisites:

- You must have the Maintainer or Owner role for the project.
- Your file must be 200 KB or smaller. The ideal image size is 192 x 192 pixels.
- The file must be named logo with the extension .png, .jpg, or .gif. For example, logo.gif.

To add a logo file to use as your project avatar:

1. In the top bar, select Search or go to and find your project.
1. In the root of your project repository, upload the logo file.

#### Upload an avatar in project settings

Prerequisites:

- You must have the Maintainer or Owner role for the project.
- Your file must be 200 KB or smaller. The ideal image size is 192 x 192 pixels.
- The image must be one of the following file types:
  - .avif
  - .bmp
  - .gif
  - .ico
  - .jpeg
  - .jpg
  - .png
  - .tiff
  - .webp

To upload an avatar in your project settings:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. In the Project avatar section, select Choose file.
1. Select your avatar file.
1. Select Save changes.

## Delete a project

- Default behavior changed to delayed project deletion for [GitLab Free](https://gitlab.com/groups/gitlab-org/-/work_items/17208) and [personal projects](https://gitlab.com/gitlab-org/gitlab/-/issues/536244) in GitLab 18.0.

By default, when you delete a project for the first time, it enters a pending deletion state.
Delete a project again to remove it immediately.

Prerequisites:

- You must have the Owner role for a project.
- Owners must be [allowed to delete projects](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#restrict-project-deletion-to-administrators).

To delete a project:

1. In the top bar, select Search or go to and find your project.
1. On the project overview page, in the upper-right corner, select Actions .
1. Select Delete.
1. On the confirmation dialog, enter the project name and select Yes, delete project.

This action adds a background job to mark a project for deletion. On GitLab.com, the project is deleted after 30 days. On GitLab Self-Managed,
you can modify the retention period through the [instance settings](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#deletion-protection).

If the user who scheduled the project deletion loses access to the project before the deletion occurs
(for example, by leaving the project, having their role downgraded, or being banned from the project),
the deletion job instead restores the project, and the project is no longer scheduled for deletion.
