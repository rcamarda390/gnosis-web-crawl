---
title: "Searching in GitLab"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/search
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Searching in GitLab."
relates_to: ["gitlab-user-search-2"]
---

# Searching in GitLab

> Source: https://docs.gitlab.com/user/search · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Searching in GitLab.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Find what you need in a growing codebase or expanding organization.
Save time by looking up specific code, work items, merge requests, and other content across your projects.
Choose from three types of search to match your needs: **basic search**,
[**advanced search**](advanced_search.md), and [**exact code search**](exact_code_search.md).

For code search, GitLab uses these types in this order:

- **Exact code search**: where you can use exact match and regular expression modes.
- **Advanced search**: when exact code search is not available.
- **Basic search**: when exact code search and advanced search are not available
  or when you search against a non-default branch.
  This type does not support group or global search.

## Available scopes

{{< history >}}

- Groups scope [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/249760) in GitLab 19.4 [with a feature flag](../../administration/feature_flags/_index.md) named `elasticsearch_group_search`. Disabled by default.
- Groups scope [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/607018) in GitLab 19.5. Feature flag `elasticsearch_group_search` removed.

{{< /history >}}

Scopes describe the type of data you're searching.
The following scopes are available for basic search:

| Scope          | Global[^disable-global-search-scopes] |    Group    | Project |
|----------------|:-------------------:|:-----------:|:-------:|
| Code           |     {{< no >}}      | {{< no >}}  | {{< yes >}} |
| Comments       |     {{< no >}}      | {{< no >}}  | {{< yes >}} |
| Commits        |     {{< no >}}      | {{< no >}}  | {{< yes >}} |
| Groups         |     {{< yes >}}     | {{< yes >}} | {{< no >}} |
| Work items     |     {{< yes >}}     | {{< yes >}} | {{< yes >}} |
| Merge requests |     {{< yes >}}     | {{< yes >}} | {{< yes >}} |
| Milestones[^global-basic-search] |     {{< yes >}}     | {{< yes >}} | {{< yes >}} |
| Projects       |     {{< yes >}}     | {{< yes >}} | {{< no >}} |
| Users          |     {{< yes >}}     | {{< yes >}} | {{< yes >}} |
| Wikis          |     {{< no >}}      | {{< no >}}  | {{< yes >}} |

[^disable-global-search-scopes]: An administrator can [disable global search scopes](#disable-global-search-scopes).
[^global-basic-search]: Global basic search returns only project milestones, not group milestones.

## Specify a search type

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/161999) in GitLab 17.4.

{{< /history >}}

To specify a search type, set the `search_type` URL parameter as follows:

- `search_type=zoekt` for [exact code search](exact_code_search.md)
- `search_type=advanced` for [advanced search](advanced_search.md)
- `search_type=basic` for basic search

`search_type` replaces the deprecated `basic_search` parameter.
For more information, see [issue 477333](https://gitlab.com/gitlab-org/gitlab/-/issues/477333).
