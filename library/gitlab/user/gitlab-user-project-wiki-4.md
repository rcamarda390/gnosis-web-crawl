---
title: "Wiki: Edit a wiki page"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Edit a wiki page."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-3.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-5.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Edit a wiki page.

## Edit a wiki page

- Sticky Edit in preview mode [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/590255) in GitLab 18.11.
- Immersive editor:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/231662) in GitLab 19.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_immersive_editor. Enabled by default.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238053) in GitLab 19.2. Feature flags wiki_immersive_editor removed.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

The wiki editor opens with a sticky header that contains:

- The page title. You can edit this inline.
- to change the page path, format, or select a template.
- A sidebar toggle to show or hide the wiki sidebar.
- and to save or discard your changes.

To edit a wiki page:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to edit, and select.
1. Edit the content.
1. Select. To add a commit message before saving, select the arrow next to
    and select.

When you preview a page and scroll, a sticky bar at the top of the page keeps
 and other actions accessible.

Unsaved changes to a wiki page are preserved in local browser storage to prevent accidental data loss.

### Create a table of contents

- Table of contents in the wiki sidebar [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/281570) in GitLab 17.2.

Wiki pages with headings in their contents automatically display a table of contents
section in the sidebar.

You can also choose to optionally display a separate table of contents section on the page
itself. To generate a table of contents from a wiki page's subheadings, use the
`[[_TOC_]]` tag. For an example, see [table of contents](by-subject/gitlab/user/gitlab-user-markdown.md).

## React to a wiki page

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/510116) in GitLab 19.1.

You can add emoji reactions directly to a wiki page. Reactions appear below the page content,
above the comments section.

To react to a wiki page:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to react to.
1. Below the page content, select an existing emoji to add your reaction, or select
     to choose a different emoji.

To remove a reaction, select the emoji again. Each user can add only one reaction of each type per page.

When you add your first reaction to a page, GitLab subscribes you to notifications for that page.

## Delete a wiki page

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to delete.
1. Select , then.
1. Confirm the deletion.
