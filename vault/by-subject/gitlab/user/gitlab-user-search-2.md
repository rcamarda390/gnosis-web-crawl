---
title: "Searching in GitLab: Restrict search access"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/search
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Searching in GitLab: Restrict search access."
relates_to: ["gitlab-user-search", "gitlab-user-search-3"]
---

# Searching in GitLab

> Source: https://docs.gitlab.com/user/search · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Searching in GitLab: Restrict search access.

## Restrict search access

{{< details >}}

- Offering: GitLab Self-Managed

{{< /details >}}

{{< history >}}

- Restricting global search to authenticated users [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/41041) in GitLab 13.4 [with a feature flag](../../administration/feature_flags/_index.md) named `block_anonymous_global_searches`. Disabled by default.
- Allowing search for unauthenticated users [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/138975) in GitLab 16.7 [with a feature flag](../../administration/feature_flags/_index.md) named `allow_anonymous_searches`. Enabled by default.
- Restricting global search to authenticated users [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/186727) in GitLab 17.11. Feature flag `block_anonymous_global_searches` removed.
- Allowing search for unauthenticated users [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/190090) in GitLab 18.0. Feature flag `allow_anonymous_searches` removed.

{{< /history >}}

Prerequisites:

- You must have administrator access to the instance.

By default, requests to `/search` and global search are available for unauthenticated users.

To restrict `/search` to authenticated users only, do one of the following:

- [Restrict visibility levels](../../administration/settings/visibility_and_access_controls.md#restrict-visibility-levels)
  for the project or group.
  If public projects are restricted, anonymous global search
  is redirected to the GitLab sign-in page.
- Restrict access in the **Admin** area:

  1. In the upper-right corner, select **Admin**.
  1. Select **Settings** > **Search**.
  1. Expand **Advanced search**.
  1. Clear the **Allow unauthenticated users to use search** checkbox.
  1. Select **Save changes**.

To restrict global search to authenticated users only:

## Restrict search access (cont. 1)

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **Settings** > **Search**.
1. Expand **Visibility and access controls**
1. Select the **Restrict global search to authenticated users only** checkbox.
1. Select **Save changes**.

## Disable global search scopes

{{< details >}}

- Offering: GitLab Self-Managed

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/179688) in GitLab 17.9.

{{< /history >}}

Prerequisites:

- You must have administrator access to the instance.

To improve the performance of your instance's global search,
you can disable one or more search scopes.
All global search scopes are enabled by default on GitLab Self-Managed instances.

To disable one or more global search scopes:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **Settings** > **Search**.
1. Expand **Visibility and access controls**.
1. Clear the checkboxes for the scopes you want to disable.
1. Select **Save changes**.

## Configure a default search scope

{{< details >}}

- Offering: GitLab Self-Managed

{{< /details >}}

Prerequisites:

- You must have administrator access to the instance.

By default, when users do not select a search scope,
a scope is selected automatically based on context and availability.
To configure a default search scope instead:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **Settings** > **Search**.
1. Expand **Visibility and access controls**.
1. From the **Default search scope** dropdown list, select a scope.
   For automatic selection, select **System default (automatic)**.
1. Select **Save changes**.

Users can override the default scope by selecting another scope.
If the default scope is not available (for example, code in global search),
a scope is selected automatically.
