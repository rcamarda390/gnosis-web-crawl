---
title: "Wiki: View changes between page versions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: View changes between page versions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-6.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-8.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: View changes between page versions.

## View changes between page versions

- Moves and renames shown in diffs [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/260204) in GitLab 19.6.

You can see the changes made in a version of a wiki page, similar to versioned diff file views:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the wiki page you're interested in.
1. Select , then to see all page versions.
1. Select the commit message in the column for the version you're interested in.

If a version includes a move or rename, the diff shows the change from the previous path
to the new path.

## Restore a wiki page to a previous version

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/383833) in GitLab 18.6.

You can restore a wiki page to any previous version from its history.
This creates a new version with the restored content while preserving the full version history.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To restore a wiki page to a previous version:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to restore.
1. Select , then.
1. Select the version you want to restore.
1. In the upper right, select.
1. In the commit dialog, add a to describe why you're restoring this version.
1. Select.

The page is restored to the selected version. All previous versions remain in the page history.

You can also restore wiki page templates using the same process.

## Sidebar

- Searching by title in the sidebar [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/156054) in GitLab 17.1.
- Limit of 15 items in the sidebar [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/158084) in GitLab 17.2.
- Sidebar [moved](https://gitlab.com/gitlab-org/gitlab/-/issues/569910) from the upper right to the upper left of the page in GitLab 18.6.
- Floating sidebar toggle [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/221019) in GitLab 18.9 with a flag named wiki_floating_sidebar_toggle. Disabled by default.
- Floating sidebar toggle [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/227437) in GitLab 18.11. Feature flag wiki_floating_sidebar_toggle removed.

Wiki pages display a sidebar that contains a list of pages in the wiki,
displayed as a nested tree, with sibling pages listed in alphabetical order.

You can find a page by its title in the wiki using the search box in
the sidebar. You can toggle the sidebar open or closed using
the sidebar toggle located in the upper-left corner of the page.

For performance reasons, the sidebar is limited to displaying 5000 entries. To
view a list of all pages, select in the sidebar.

### Customize sidebar

You can manually edit the contents of the sidebar navigation.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

This process creates a wiki page named _sidebar that fully
replaces the default sidebar navigation:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. In the upper-left corner of the page, select .
1. When complete, select.

A _sidebar example, formatted with Markdown:

```markdown
### Home

- [Hello World](hello)
- [Foo](foo)
- [Bar](bar)

---

- [Sidebar](_sidebar)
```

## Enable or disable a project wiki

Wikis are enabled by default in GitLab. Project [administrators](https://docs.gitlab.com/permissions.md)
can enable or disable a project wiki by following the instructions in
[sharing and permissions](by-subject/gitlab/user/gitlab-user-project-settings.md).

Administrators for GitLab Self-Managed can
[configure additional wiki settings](https://docs.gitlab.com/administration/wikis/_index.md).

You can disable group wikis from the [group settings](https://docs.gitlab.com/user/project/group.md#configure-group-wiki-visibility).
