---
title: "Wiki: Create a table of contents"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Wiki: Create a table of contents."
relates_to: ["gitlab-user-project-wiki", "gitlab-user-project-wiki-4", "gitlab-user-project-wiki-6"]
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wiki: Create a table of contents.

## Create a table of contents

{{< history >}}

- Table of contents in the wiki sidebar [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/281570) in GitLab 17.2.

{{< /history >}}

Wiki pages with headings in their contents automatically display a table of contents
section in the sidebar.

You can also choose to optionally display a separate table of contents section on the page
itself. To generate a table of contents from a wiki page's subheadings, use the
`[[_TOC_]]` tag. For an example, see [table of contents](../../markdown.md#table-of-contents).

## React to a wiki page

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/510116) in GitLab 19.1.

{{< /history >}}

You can add emoji reactions directly to a wiki page. Reactions appear below the page content,
above the comments section.

To react to a wiki page:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the page you want to react to.
1. Below the page content, select an existing emoji to add your reaction, or select
   **Add reaction** ({{< icon name="slight-smile" >}}) to choose a different emoji.

To remove a reaction, select the emoji again. Each user can add only one reaction of each type per page.

When you add your first reaction to a page, GitLab subscribes you to notifications for that page.

## Delete a wiki page

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the page you want to delete.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Delete page**.
1. Confirm the deletion.

## Move or rename a wiki page

{{< history >}}

- Redirects for moved or renamed wiki pages [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/257892) in GitLab 17.1 [with a feature flag](../../../administration/feature_flags/_index.md) named `wiki_redirection`. Enabled by default.
- Separation of page title and path [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/30758) in GitLab 17.2 [with feature flags](../../../administration/feature_flags/_index.md) named `wiki_front_matter` and `wiki_front_matter_title`. Enabled by default.
- Feature flags `wiki_redirection`, `wiki_front_matter`, and `wiki_front_matter_title` removed in GitLab 17.3.

{{< /history >}}

In GitLab 17.1 and later, when you move or rename a page, a redirect is
automatically set up from the old page to the new page. A list of redirects
is stored in the `.gitlab/redirects.yml` file in the wiki repository.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the page you want to move or rename.
1. Select **Edit**.
1. In the editor header, select **Edit page options** ({{< icon name="chevron-down" >}}).
1. To move the page, change the **Path** field. For example,
   if you have a wiki page called `About` under `Company` and you want to
   move it to the wiki's root, change the **Path** from `About` to `/About`.
1. To rename the page, change the **Path**.
1. Select **Save changes**.

## Export a wiki page

You can export a wiki page as a PDF file:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the page you want to export.
1. In the upper right, select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then select **Print as PDF**.

A PDF of the wiki page is created.
