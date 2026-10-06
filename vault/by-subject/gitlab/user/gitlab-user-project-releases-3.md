---
title: "Releases: Release assets as Generic packages"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/releases
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Releases: Release assets as Generic packages."
relates_to: ["gitlab-user-project-releases", "gitlab-user-project-releases-2", "gitlab-user-project-releases-4"]
---

# Releases

> Source: https://docs.gitlab.com/user/project/releases · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Releases: Release assets as Generic packages.

## Release assets as Generic packages

You can use [Generic packages](../../packages/generic_packages/_index.md) to host your release assets.

To create a release with packaged assets:

1. From a CI/CD pipeline, build your package files.
1. Create a release with the `glab` CLI job:

   ```yaml
   Create Release:
     stage: release
     image: registry.gitlab.com/gitlab-org/cli:latest
     rules:
       - if: $CI_COMMIT_TAG
     script:
       - |
         glab release create "$CI_COMMIT_TAG" \
         --name "Release ${VERSION}" \
         --notes "Your release notes here" \
         path/to/your/release-asset-file \
         --use-package-registry
   ```

   For every asset you want to include, add an additional `--assets-link` link.

## Upcoming releases

You can create a release ahead of time by using the [Releases API](../../../api/releases/_index.md#upcoming-releases).
When you set a future `released_at` date, an **Upcoming Release** badge is displayed next to the
release tag. When the `released_at` date and time has passed, the badge is automatically removed.

![An upcoming release](img/upcoming_release_v18_8.png)

## Historical releases

You can create a release in the past using either the
[Releases API](../../../api/releases/_index.md#historical-releases) or the UI. When you set
a past `released_at` date, a **Historical release** badge is displayed next to
the release tag. Due to being released in the past, [release evidence](release_evidence.md)
is not available.

## Edit a release

To edit the details of a release after it's created, you can use the
[Update a release API](../../../api/releases/_index.md#update-a-release) or the UI.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

In the UI:

1. In the left sidebar, select **Deploy** > **Releases**.
1. In the upper-right corner of the release you want to modify, select **Edit this release** (the pencil icon).
1. On the **Edit Release** page, change the release's details.
1. Select **Save changes**.

## Delete a release

When you delete a release, its assets are also deleted. However, the associated
Git tag is not deleted.
Deleting a Git tag associated with a release also deletes the release.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role. Read more about [Release permissions](#release-permissions).

To delete a release, use either the
[Delete a release API](../../../api/releases/_index.md#delete-a-release) or the UI.

In the UI:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Deploy** > **Releases**.
1. In the upper-right corner of the release you want to delete, select **Edit this release**
   ({{< icon name="pencil" >}}).
1. On the **Edit Release** page, select **Delete**.
1. Select **Delete release**.
