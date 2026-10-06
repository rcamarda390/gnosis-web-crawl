---
title: "Badges: View the URL of pipeline badges"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Badges: View the URL of pipeline badges."
relates_to: ["gitlab-user-project-badges", "gitlab-user-project-badges-2", "gitlab-user-project-badges-4"]
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Badges: View the URL of pipeline badges.

## View the URL of pipeline badges

You can view the exact link for your badges.
Then you can use the link to embed the badge in your HTML or Markdown pages.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **CI/CD**.
1. Expand **General pipelines**.
1. In the **Pipeline status**, **Coverage report**, or **Latest release** sections, view the URLs for the images.

> [!note]
> The pipeline status badge is based on specific Git revisions (branches). Ensure you select the appropriate branch to view the correct pipeline status.

## Customize badges

{{< details >}}

- Status: Beta

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/180832) in GitLab 18.5 [with a feature flag](../../administration/feature_flags/_index.md) named `custom_project_badges`. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/issues/574344) in GitLab 18.6.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/574344) in GitLab 19.2. Feature flag `custom_project_badges` removed.

{{< /history >}}

You can customize how badges appear in your project:

- [Basic customization](#basic-customization) works for all badge types.
- [Advanced customization](#custom-badges) is available only for custom badges.

## Basic customization

You can customize the following aspects of all badge types:

- [Style](#style)
- [Key text](#key-text)
- [Key width](#key-width)
- [Value width](#value-width)

#### Style

Pipeline, coverage, release, and custom badges can be rendered in different styles by adding the `style=style_name` parameter to the URL. Two styles are available:

- Flat (default):

  ```plaintext
  https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg?style=flat
  ```

  ![Coverage badge showing 95.00% coverage.](img/badge_flat.svg)

- Flat square:

  ```plaintext
  https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg?style=flat-square
  ```

  ![Coverage badge showing 95.00% coverage in a flat square style.](img/badge_flat_square.svg)

#### Key text

The text for the left side on the badge can be customized. For example, to differentiate between multiple coverage jobs that run in the same pipeline.

Customize the badge key text by adding the `key_text=custom_text` parameter to the URL:

```plaintext
https://gitlab.example.com/gitlab-org/gitlab/badges/main/coverage.svg?job=karma&key_text=Frontend+Coverage&key_width=130
```

![Frontend Coverage badge showing 95.00% coverage.](img/badge_custom_text.svg)

#### Key width

Customize the badge key width by adding the `key_width=width` parameter to the URL:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/coverage.svg?key_width=130
```

#### Value width

Customize the badge value width by adding the `value_width=width` parameter to the URL:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/coverage.svg?value_width=130
```
