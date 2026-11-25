---
title: "Searching in GitLab"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/search
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Searching in GitLab."
relates_to:
  - by-subject/gitlab/user/gitlab-user-search-2.md
---

# Searching in GitLab

> Source: https://docs.gitlab.com/user/search · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Searching in GitLab.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Find what you need in a growing codebase or expanding organization.
Save time by looking up specific code, work items, merge requests, and other content across your projects.
Choose from three types of search to match your needs: basic search,
[advanced search](https://docs.gitlab.com/user/advanced_search.md), and [exact code search](https://docs.gitlab.com/user/exact_code_search.md).

For code search, GitLab uses these types in this order:

- Exact code search: where you can use exact match and regular expression modes.
- Advanced search: when exact code search is not available.
- Basic search: when exact code search and advanced search are not available
  or when you search against a non-default branch.
  This type does not support group or global search.

## Available scopes

- Groups [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/249760) in GitLab 19.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named elasticsearch_group_search. Disabled by default.
- Groups [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/607018) in GitLab 19.5. Feature flag elasticsearch_group_search removed.
- Group basic search [changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/632917) to return milestones of subgroups in GitLab 19.6.

Scopes describe the type of data you're searching.
The following scopes are available for basic search:

| Scope          | Global[^disable-global-search-scopes] |    Group    | Project |
|----------------|:-------------------:|:-----------:|:-------:|
| Code | No | No | Yes |
| Comments | No | No | Yes |
| Commits | No | No | Yes |
| Groups | Yes | Yes | No |
| Work items | Yes | Yes | Yes |
| Merge requests | Yes | Yes | Yes |
| Milestones[^basic-search-milestones] | Yes | Yes | Yes |
| Projects | Yes | Yes | No |
| Users | Yes | Yes | Yes |
| Wikis | No | No | Yes |

[^disable-global-search-scopes]: An administrator can disable global search scopes.
[^basic-search-milestones]: Global basic search returns only project milestones.
    Group basic search returns milestones of the group, its parent groups, and its subgroups
    and milestones of projects in the group and its subgroups.
    Project basic search returns milestones of the project, its group, and the parent groups of that group.
    In global and group basic search, milestones of archived groups and projects are returned only when you
    include archived projects.

## Specify a search type

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/161999) in GitLab 17.4.

To specify a search type, set the search_type URL parameter as follows:

- search_type=zoekt for [exact code search](https://docs.gitlab.com/user/exact_code_search.md)
- search_type=advanced for [advanced search](https://docs.gitlab.com/user/advanced_search.md)
- search_type=basic for basic search

search_type replaces the deprecated basic_search parameter.
For more information, see [issue 477333](https://gitlab.com/gitlab-org/gitlab/-/issues/477333).
