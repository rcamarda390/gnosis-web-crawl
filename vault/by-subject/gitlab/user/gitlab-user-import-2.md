---
title: "Import and migrate to GitLab: Migrate by engaging Professional Services"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/import
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Import and migrate to GitLab: Migrate by engaging Professional Services."
relates_to: ["gitlab-user-import"]
---

# Import and migrate to GitLab

> Source: https://docs.gitlab.com/user/import · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Import and migrate to GitLab: Migrate by engaging Professional Services.

## Migrate by engaging Professional Services

If you prefer, you can engage GitLab Professional Services to migrate groups and projects to GitLab instead of doing it
yourself. For more information, see the [Professional Services catalog](https://about.gitlab.com/services/catalog/).

## View project import history

You can view all project imports you created. This list includes:

- Paths of source projects if projects were imported from external systems, or import method if GitLab projects were
  migrated.
- Paths of destination projects.
- Start date of each import.
- Status of each import.
- Error details if any errors occurred.

The history also includes projects created from either:

- [Built-in](../project/_index.md#create-a-project-from-a-built-in-template) templates.
- [Custom](../project/_index.md#create-a-project-from-a-custom-template) templates.

GitLab uses [import repository by URL](third_party_systems/repo_by_url.md) to create a new project from a template.

To view project import history:

1. In the upper-right corner, select **Create new** ({{< icon name="plus" >}}) and **New project/repository**.
1. Select **Import project**.
1. In the upper-right corner, select the **History** link.
1. If there are any errors for a particular import, select **Details** to see them.

## Importing projects with LFS objects

When importing a project that contains LFS objects, if the project has an [`.lfsconfig`](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-config.adoc)
file with a URL host (`lfs.url`) different from the repository URL host, LFS files are not downloaded.

## Related topics

- [Moving repositories managed by GitLab](../../administration/operations/moving_repositories.md).
