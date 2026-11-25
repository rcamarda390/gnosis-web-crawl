---
title: "Badges: Latest release badges"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Badges: Latest release badges."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-badges.md
  - by-subject/gitlab/user/gitlab-user-project-badges-3.md
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Badges: Latest release badges.

## Latest release badges

The latest release badge indicates the latest release tag name for your project.
If there is no release, it shows none.

You can access a latest release badge image by using the following link:

```plaintext
https://gitlab.example.com/<namespace>/<project>/-/badges/release.svg
```

By default, the badge fetches the release sorted using the [released_at](https://docs.gitlab.com/api/releases/_index.md#create-a-release)
time with the ?order_by query parameter.

```plaintext
https://gitlab.example.com/<namespace>/<project>/-/badges/release.svg?order_by=release_at
```

You can change the width of the release name field by using the value_width parameter.
The value must be between 1 and 200, and the default value is 54.
If you set an out of range value, GitLab automatically adjusts it to the default value.

## Project badges

Badges can be added to a project by Maintainers or Owners, and are visible on the project's Overview page.
If you find that you have to add the same badges to several projects, you might want to add them at the group level.

### Example project badge: Pipeline Status

A common project badge presents the GitLab CI pipeline status.

To add this badge to a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > General.
1. Expand Badges.
1. Under Name, enter _Pipeline Status_.
1. Under Link, enter the following URL:
   https://gitlab.example.com/%{project_path}/-/commits/%{default_branch}
1. Under Badge image URL, enter the following URL:
   https://gitlab.example.com/%{project_path}/badges/%{default_branch}/pipeline.svg
1. Select Add badge.

## Group badges

Badges can be added to a group by Owners, and are visible on the Overview
page of any project that belongs to the group.
By adding a badge to a group, you add and enforce a project-level badge
for all projects in the group.

> [!note]
> While these badges appear as project-level badges in the codebase, they
> cannot be edited or deleted at the project level.

If you need individual badges for each project, either:

- Add the badge at the project level.
- Use placeholders.

## View badges

To view badges available in a project or group:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > General.
1. Expand Badges.

## Add a badge

To add a new badge to a project or group:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > General.
1. Expand Badges.
1. Select Add badge.
1. In the Name text box, enter the name of your badge.
1. In the Link text box, enter the URL that the badges should point to.
1. In the Badge image URL text box, enter the URL of the image you want to display for the badge.
1. Select Add badge.

## View the URL of pipeline badges

You can view the exact link for your badges.
Then you can use the link to embed the badge in your HTML or Markdown pages.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > CI/CD.
1. Expand General pipelines.
1. In the Pipeline status, Coverage report, or Latest release sections, view the URLs for the images.

> [!note]
> The pipeline status badge is based on specific Git revisions (branches). Ensure you select the appropriate branch to view the correct pipeline status.

## Customize badges

- Status: Beta

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/180832) in GitLab 18.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named custom_project_badges. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/issues/574344) in GitLab 18.6.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/574344) in GitLab 19.2. Feature flag custom_project_badges removed.

You can customize how badges appear in your project:

- Basic customization works for all badge types.
- Advanced customization is available only for custom badges.
