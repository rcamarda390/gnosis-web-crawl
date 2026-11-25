---
title: "Releases"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/releases
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Releases."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-releases-2.md
---

# Releases

> Source: https://docs.gitlab.com/user/project/releases · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Releases.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Create a release to package your project at critical milestones. Releases combine code, binaries, documentation,
and release notes into a complete snapshot of your project.
When a release is created, GitLab automatically tags your code, archives a snapshot, and generates
audit-ready evidence. This creates a permanent record that's perfect for compliance requirements and
can give your users confidence in your development process.

Your users benefit from:

- Easy access to the latest stable version and installation packages
- Clear documentation about new features and fixes
- Ability to download specific versions with their corresponding assets
- Simple way to track your project's evolution over time

> [!warning]
> Deleting a Git tag associated with a release also deletes the release.

When you create a release, or after, you can:

- Add release notes.
- Add a message for the Git tag associated with the release.
- Associate milestones with it.
- Attach [release assets](https://docs.gitlab.com/user/project/release_fields.md#release-assets), like runbooks or packages.

## View releases

To view a list of releases:

- In the left sidebar, select Deploy > Releases, or
- On the project's overview page, if at least one release exists, select the number of releases.

Number of Releases

  - On public projects, this number is visible to all users.
  - On private projects, this number is visible to users with at least the Reporter
    [role](https://docs.gitlab.com/permissions.md#project-permissions).

## Download release assets

Open the release and scroll to.
When the release has notes, this section appears below.
If is collapsed, expand it to see the download links.

## Sort releases

To sort releases by Released date or Created date, select from the sort order dropdown list. To
switch between ascending or descending order, select Sort order.

Sort releases dropdown list options

## Permanent link to latest release

You can access the latest release page through a permanent link.
GitLab always redirects the permanent link URL to the address of the latest release page.

The format of the URL is:

```plaintext
https://gitlab.example.com/namespace/project/-/releases/permalink/latest
```

You can also add a suffix to the permanent link URL. For example, if the latest release is v17.7.0#release in the gitlab-org namespace and gitlab-runner project, the readable link would be:

```plaintext
https://gitlab.com/gitlab-org/gitlab-runner/-/releases/v17.7.0#release
```

You can access the latest release URL with the following permanent link:

```plaintext
https://gitlab.com/gitlab-org/gitlab-runner/-/releases/permalink/latest#release
```

To learn about adding permanent links to release assets, see [Permanent links to latest release assets](https://docs.gitlab.com/user/project/release_fields.md#permanent-links-to-latest-release-assets).

#### Sorting preferences

By default, GitLab fetches the release using released_at time. The use of the query parameter ?order_by=released_at is optional, and support for ?order_by=semver is tracked [in this issue](https://gitlab.com/gitlab-org/gitlab/-/issues/352945).

## Track releases with an RSS feed

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/269594) in GitLab 19.6 to list only the newest 100 releases [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named project_releases_atom_limit. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

GitLab provides an RSS feed of a project's releases. The feed lists the newest 100 releases.
To list all releases of a project, use the [Releases API](https://docs.gitlab.com/api/releases/_index.md#list-releases).

To view the feed:

1. For projects you are a member of:
   1. In the top bar, select Search or go to and find your project.
   1. Select Deploy > Releases.
1. For all projects:
   1. Go to the Project overview page.
   1. In the right sidebar, select Releases .
1. In the upper-right corner, select the feed symbol .
