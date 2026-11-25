---
title: "Searching in GitLab: Global search validation"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/search
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Searching in GitLab: Global search validation."
relates_to:
  - by-subject/gitlab/user/gitlab-user-search.md
  - by-subject/gitlab/user/gitlab-user-search-2.md
  - by-subject/gitlab/user/gitlab-user-search-4.md
---

# Searching in GitLab

> Source: https://docs.gitlab.com/user/search · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Searching in GitLab: Global search validation.

## Global search validation

Global search ignores and logs as abusive any search that includes:

- Fewer than two characters
- A term longer than 100 characters (URL search terms must not exceed 200 characters)
- A stop word only (for example, the, and, or if)
- An unknown scope
- group_id or project_id that is not completely numeric
- repository_ref or project_ref with special characters not allowed by [Git refname](https://git-scm.com/docs/git-check-ref-format)

Global search only flags with an error any search that includes more than:

- 4096 characters
- 64 terms

Partial matches are not supported in issue search.
For example, when you search issues for play, the query does not return issues that contain display.
However, the query matches all possible variations of the string (for example, plays).

## Autocomplete suggestions

- Showing only users from authorized projects and groups [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/442091) in GitLab 17.10 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named users_search_scoped_to_authorized_namespaces_advanced_search, users_search_scoped_to_authorized_namespaces_basic_search, and users_search_scoped_to_authorized_namespaces_basic_search_by_ids. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/185577) in GitLab 17.11. Feature flags users_search_scoped_to_authorized_namespaces_advanced_search, users_search_scoped_to_authorized_namespaces_basic_search, and users_search_scoped_to_authorized_namespaces_basic_search_by_ids removed.

> [!flag]
> The availability of this feature is controlled by feature flags.
> For more information, see the history.

As you type in the search box, autocomplete suggestions are displayed for:

- Projects and groups
- Users from authorized projects and groups
- Help pages
- Project features (for example, milestones)
- Settings (for example, user settings)
- Recently viewed merge requests
- Recently viewed work items
- [GitLab Flavored Markdown references](by-subject/gitlab/user/gitlab-user-markdown.md) for work items in a project

## Search in all GitLab

To search in all GitLab:

1. In the top bar, select Search or go to.
1. Type your search query. You must type at least two characters.
1. Press <kbd>Enter</kbd> to search, or select from the list.

The results are displayed. To filter the results, in the left sidebar, select a filter.

## Search in a project

To search in a project:

1. In the top bar, select Search or go to and find your project.
1. Select Search or go to again and type the string you want to search for.
1. Press <kbd>Enter</kbd> to search, or select from the list.

The results are displayed. To filter the results, in the left sidebar, select a filter.

## Include archived projects in search results

By default, archived projects are excluded from search results.
To include archived projects in search results:

1. On the search page, in the left sidebar, select the Include archived checkbox.
1. In the left sidebar, select Apply.

## Search for code

To search for code in a project:

1. In the top bar, select Search or go to and find your project.
1. Select Search or go to again and type the code you want to search for.
1. Press <kbd>Enter</kbd> to search, or select from the list.

Code search shows only the first result in the file.
To search for code in all GitLab, ask your administrator to enable [advanced search](https://docs.gitlab.com/user/advanced_search.md).

### View Git blame from code search

After you find search results, you can view who made the last change to the line
where the results were found.

1. From the code search result, hover over the line number.
1. On the left, select View blame.

### Filter code search results by language

To filter code search results by one or more languages:

1. On the code search page, in the left sidebar, select one or more languages.
1. In the left sidebar, select Apply.
