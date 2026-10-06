---
title: "Wiki"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Wiki."
relates_to: ["gitlab-user-project-wiki-2"]
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wiki.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Wiki provides project and group documentation in a familiar format.
Wiki pages:

- Generate technical documentation, guides, and knowledge bases in Markdown, RDoc, AsciiDoc, or Org formats.
- Create collaborative documents that integrate directly with GitLab projects and groups.
- Store documentation in Git repositories for version control and collaboration.
- Support custom navigation and organization through sidebar customization.
- Export content as PDF files for offline access and sharing.
- Maintain your content separately from your codebase while keeping it in the same project.
- Support emoji reactions on pages for feedback and engagement.

Each wiki is a separate Git repository.
You can create and edit wiki pages through the GitLab web interface or
[locally using Git](#create-or-edit-wiki-pages-locally).
Wiki pages written in Markdown support all [Markdown features](../../markdown.md) and provide
[wiki-specific behavior](markdown.md) for links.

Wiki pages display a [sidebar](#sidebar), which you can customize.

## View a project wiki

To access a project wiki:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Plan** > **Wiki**.

If **Plan** > **Wiki** is not listed in the left sidebar of your project, a project administrator
has [disabled it](#enable-or-disable-a-project-wiki).

## Configure a default branch for your wiki

Your wiki repository inherits the [default branch name](../repository/branches/default.md)
from your instance or group. If no custom branch name is configured, GitLab uses `main`.
To rename your wiki's default branch, [update the default branch name in your repository](../repository/branches/default.md#update-the-default-branch-name-in-your-repository).

## Create the wiki home page

{{< history >}}

- Separation of page title and path [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/30758) in GitLab 17.2 [with feature flags](../../../administration/feature_flags/_index.md) named `wiki_front_matter` and `wiki_front_matter_title`. Enabled by default.
- Feature flags `wiki_front_matter` and `wiki_front_matter_title` removed in GitLab 17.3.
- Immersive editor:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/231662) in GitLab 19.1 [with a feature flag](../../../administration/feature_flags/_index.md) named `wiki_immersive_editor`. Enabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238053) in GitLab 19.2. Feature flags `wiki_immersive_editor` removed.

{{< /history >}}

When a wiki is created, it is empty. On your first visit, you can create the
home page users see when viewing the wiki. This page requires a specific path
to be used as your wiki's home page. To create it:

## Create the wiki home page (cont. 1)

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Create your first page**.
1. Optional. Change the **Title** of the home page.
1. GitLab requires this first page to have the path `home`. The page on this
   path serves as the front page for your wiki.
1. Optional. Select **Edit page options** ({{< icon name="chevron-down" >}}) to:
   - Change the **Path** of the page. By default, the path is generated from the title.
     Page paths use [special characters](#special-characters-in-page-paths) for subdirectories and formatting,
     and have [length restrictions](#length-restrictions-for-file-and-directory-names).
   - Change the content **Format**.
   - Select a **Template**. For more information, see [from a template](#from-a-template).
1. Add a welcome message for your home page in the content area. You can
   always edit it later.
1. Select **Create page**. To add a commit message before saving, select the arrow next to
   **Create page** and select **Save changes with message**.
