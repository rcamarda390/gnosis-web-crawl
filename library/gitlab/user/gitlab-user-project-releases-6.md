---
title: "Releases: Troubleshooting"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/releases
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Releases: Troubleshooting."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-releases.md
  - by-subject/gitlab/user/gitlab-user-project-releases-5.md
---

# Releases

> Source: https://docs.gitlab.com/user/project/releases · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Releases: Troubleshooting.

## Troubleshooting

### Errors when creating, updating, or deleting releases and their assets

If the release is associated with a [protected tag](https://docs.gitlab.com/user/protected_tags.md),
the UI/API request might result in authorization failures, such as:

- 403 Forbidden
- Something went wrong while creating a new release

Make sure that the user or a service/bot account is allowed to
[create the protected tag](https://docs.gitlab.com/user/protected_tags.md#configure-protected-tags) too.

See the release permissions for more information.

### Note about storage

This feature is built on top of Git tags, so virtually no extra data is needed besides what's required to create the release itself. Additional assets and the release evidence that is automatically generated consume storage.

### GitLab CLI version requirement

The way of using the [release keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md) is planned to change.
The release-cli tool is [being replaced](https://gitlab.com/groups/gitlab-org/-/epics/15437) by the [GitLab CLI tool](https://gitlab.com/gitlab-org/cli/).

You must use GitLab CLI tool v1.58.0 or higher, or you could receive one of these error messages or warnings:

- Error: glab command not found. Please install glab v1.58.0 or higher.
- Error: Please use glab v1.58.0 or higher.
- Warning: release-cli will not be supported after 20.0. Please use glab version >= 1.58.0.

There are two ways to have the GitLab CLI tool:

- If you use the registry.gitlab.com/gitlab-org/release-cli:<version> container image,
  you can start using either registry.gitlab.com/gitlab-org/cli:v1.58.0 or
  registry.gitlab.com/gitlab-org/release-cli:v0.24.0, which contains glab v1.58.0.
- If you manually installed the release-cli or GitLab CLI tool on your runners,
  make sure the GitLab CLI version is at least v1.58.0.
