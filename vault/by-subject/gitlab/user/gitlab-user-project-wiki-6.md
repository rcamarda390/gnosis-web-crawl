---
title: "Wiki: Creating diagrams in the wiki using Draw.io"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Wiki: Creating diagrams in the wiki using Draw.io."
relates_to: ["gitlab-user-project-wiki", "gitlab-user-project-wiki-5", "gitlab-user-project-wiki-7"]
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wiki: Creating diagrams in the wiki using Draw.io.

## Creating diagrams in the wiki using Draw.io

With the diagrams.net integration, you can create and embed SVG diagrams on wiki pages. The diagram editor is available in both the plain text editor and the rich text editor.

On GitLab.com, this integration is enabled for all users and does not require any additional configuration.

On GitLab Self-Managed, you can integrate with the free diagrams.net website or host your own diagrams.net site in offline environments.

To set up the integration, you must:

1. Choose to integrate with the free diagrams.net website or configure your diagrams.net server.
1. Enable the integration.

After completing the integration, the diagrams.net editor opens with the URL you provided.

## Wiki page templates

You can create templates to use when creating new pages, or to apply
to existing pages. Templates are wiki pages that are stored in the `templates/`
directory in the wiki repository.

## Create a template

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Templates**.
1. Select **New Template**.
1. Enter the template title, format, and content.

The template path is generated from the title and cannot be edited. To rename a template,
change its title. The title is stored only as part of the path, so applying the template
to a page does not insert any title metadata into the page content. To create nested
templates, use `/` as a path separator in the title.

Templates of a particular format can only be applied to pages of the same format.
For example, Markdown templates only apply to Markdown pages.

## Apply a template

When you are [creating](#create-a-new-wiki-page) or [editing](#edit-a-wiki-page) a wiki page,
you can apply a template.

Prerequisites:

- You must have [created](#create-a-template) at least one template already.

1. In the **Content** section, select the **Choose a template** dropdown list.
1. Select a template from the list. If the page already has some content, a warning displays
   indicating that the existing content will be overwritten.
1. Select **Apply template**.

## Restore a page template to a previous version

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/383833) in GitLab 18.6.

{{< /history >}}

You can restore a wiki page template to any previous version from its history.
This creates a new version with the restored content while preserving the full version history.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To restore a wiki page template to a previous version:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Templates**.
1. Select a template.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Template history**.
1. Select the version you want to restore.
1. In the upper right, select **Restore this version**.
1. In the commit dialog, add a **Commit message** to describe why you're restoring this version.
1. Select **Restore**.

The page template is restored to the selected version. All previous versions remain in the page history.

You can also [restore wiki pages](#restore-a-wiki-page-to-a-previous-version) using the same process.
