---
title: "Wiki: Create a new wiki page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Create a new wiki page."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-3.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Create a new wiki page.

## Create a new wiki page

- Separation of page title and path [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/30758) in GitLab 17.2 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_front_matter and wiki_front_matter_title. Enabled by default.
- Feature flags wiki_front_matter and wiki_front_matter_title removed in GitLab 17.3.
- Create a wiki page from the top bar [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/591976) in GitLab 18.10.
- Immersive editor:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/231662) in GitLab 19.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_immersive_editor. Enabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238053) in GitLab 19.2. Feature flags wiki_immersive_editor removed.

Prerequisites:

- The Developer, Maintainer, or Owner role.

To create a new wiki page from a project or group:

1. On the top bar, select and find your group or project.
1. In the upper-right corner, select , then.

Alternatively:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select , then on this page, or any other wiki page.

After opening the new page form, complete the following steps:

1. Add a for your new page in the editor header.
1. Optional. Select to:
   - Change the of the page. By default, the path is generated from the title.
     Page paths use special characters for subdirectories and formatting,
     and have length restrictions.
   - Change the content.
   - Select a. For more information, see from a template.
1. Optional. Add content to your wiki page.
1. Optional. Attach a file, and GitLab stores it in the wiki's Git repository.
1. Select. To add a commit message before saving, select the arrow next to
    and select.

## From a template

- Create a new wiki page directly from a template [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/474328) in GitLab 18.6.

You can create a new wiki page from a template if you have at least one
template in your project.

Prerequisites:

- You must have created at least one template already.

From template list:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select to view all available templates.
1. Next to the template you want to use, select.
1. The new page form opens with:
   - The template content pre-filled in the content area.
   - The template selected in the template dropdown list.
1. Enter a title for your new page.
1. Modify the content as needed.
1. Select.

From template page:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select to view all available templates.
1. Choose and select the template you want to use.
1. In the page header, select.
1. The new page form opens with the current template pre-selected and its content loaded.
1. Enter a title for your new page.
1. Modify the content as needed.
1. Select.

From new page form:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select.
1. In the dropdown list, select your desired template.
1. The template content is automatically loaded into the content area.
1. Enter a title for your page.
1. Modify the content as needed.
1. Select.
