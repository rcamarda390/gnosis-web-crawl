---
title: "Wiki: Create a new wiki page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Wiki: Create a new wiki page."
relates_to: ["gitlab-user-project-wiki", "gitlab-user-project-wiki-3"]
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wiki: Create a new wiki page.

## Create a new wiki page

{{< history >}}

- Separation of page title and path [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/30758) in GitLab 17.2 [with feature flags](../../../administration/feature_flags/_index.md) named `wiki_front_matter` and `wiki_front_matter_title`. Enabled by default.
- Feature flags `wiki_front_matter` and `wiki_front_matter_title` removed in GitLab 17.3.
- Create a wiki page from the top bar [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/591976) in GitLab 18.10.
- Immersive editor:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/231662) in GitLab 19.1 [with a feature flag](../../../administration/feature_flags/_index.md) named `wiki_immersive_editor`. Enabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238053) in GitLab 19.2. Feature flags `wiki_immersive_editor` removed.
{{< /history >}}

Prerequisites:

- The Developer, Maintainer, or Owner role.

To create a new wiki page from a project or group:

1. On the top bar, select **Search or go to** and find your group or project.
1. In the upper-right corner, select **Create new** ({{< icon name="plus" >}}), then **New wiki page**.

Alternatively:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **New page** on this page, or any other wiki page.

After opening the new page form, complete the following steps:

## Create a new wiki page (cont. 1)

1. Add a **Title** for your new page in the editor header.
1. Optional. Select **Edit page options** ({{< icon name="chevron-down" >}}) to:
   - Change the **Path** of the page. By default, the path is generated from the title.
     Page paths use [special characters](#special-characters-in-page-paths) for subdirectories and formatting,
     and have [length restrictions](#length-restrictions-for-file-and-directory-names).
   - Change the content **Format**.
   - Select a **Template**. For more information, see [from a template](#from-a-template).
1. Optional. Add content to your wiki page.
1. Optional. Attach a file, and GitLab stores it in the wiki's Git repository.
1. Select **Create page**. To add a commit message before saving, select the arrow next to
   **Create page** and select **Save changes with message**.
