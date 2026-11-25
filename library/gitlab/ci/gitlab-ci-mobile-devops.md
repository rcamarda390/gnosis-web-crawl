---
title: "Mobile DevOps"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/mobile_devops
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Mobile DevOps."
relates_to:
---

# Mobile DevOps

> Source: https://docs.gitlab.com/ci/mobile_devops · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Mobile DevOps.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Build, sign, and release native and cross-platform mobile apps for Android and iOS by using GitLab CI/CD.
GitLab Mobile DevOps provides tools and best practices to automate your mobile app development workflow.

GitLab Mobile DevOps integrates key mobile development capabilities into the GitLab DevSecOps platform:

- Build environments for iOS and Android development
- Secure code signing and certificate management
- App store distribution for Google Play and Apple App Store

## Build environments

For complete control over the build environment, you can use [GitLab-hosted runners](by-subject/gitlab/ci/gitlab-ci-runners.md),
or set up [self-managed runners](https://docs.gitlab.com/runner/#use-self-managed-runners).

## Code signing

All Android and iOS apps must be securely signed before being distributed through
the various app stores. Signing ensures that applications haven't been tampered with
before reaching a user's device.

With [project-level secure files](https://docs.gitlab.com/secure_files/_index.md), you can store the following
in GitLab, so that they can be used to securely sign apps in CI/CD builds:

- Keystores
- Provision profiles
- Signing certificates

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [Project-level secure files demo](https://www.youtube.com/watch?v=O7FbJu3H2YM).

## Distribution

Signed builds can be uploaded to the Google Play Store or Apple App Store by using
the Mobile DevOps Distribution integrations.

## Related topics

For step-by-step guidance on implementing Mobile DevOps, see:

- [Tutorial: Build Android apps with GitLab Mobile DevOps](https://docs.gitlab.com/ci/mobile_devops_tutorial_android.md)
- [Tutorial: Build iOS apps with GitLab Mobile DevOps](https://docs.gitlab.com/ci/mobile_devops_tutorial_ios.md)
