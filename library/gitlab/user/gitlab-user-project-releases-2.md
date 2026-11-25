---
title: "Releases: Create a release"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/releases
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Releases: Create a release."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-releases.md
  - by-subject/gitlab/user/gitlab-user-project-releases-3.md
---

# Releases

> Source: https://docs.gitlab.com/user/project/releases · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Releases: Create a release.

## Create a release

You can create a release:

- Using a job in your CI/CD pipeline.
- In the Releases page.
- Using the [Releases API](https://docs.gitlab.com/api/releases/_index.md#create-a-release).

## Create a release in the Releases page

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for a project. For more information, read
  Release permissions.

To create a release in the Releases page:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Deploy > Releases and select New release.
1. From the [Tag name](https://docs.gitlab.com/user/project/release_fields.md#tag-name) dropdown list, either:
   - Select an existing Git tag. Selecting an existing tag that is already associated with a release
     results in a validation error.
   - Enter a new Git tag name.
     1. From the Create tag popover, select a branch or commit SHA to use when
        creating the new tag.
     1. Optional. In the Set tag message text box, enter a message to create an
        [annotated tag](https://git-scm.com/book/en/v2/Git-Basics-Tagging#_annotated_tags).
     1. Select Save.
1. Optional. Enter additional information about the release, including:
   - [Title](https://docs.gitlab.com/user/project/release_fields.md#title).
   - Milestones.
   - [Release notes](https://docs.gitlab.com/user/project/release_fields.md#release-notes-description).
   - Whether or not to include the [Tag message](https://docs.gitlab.com/user/repository/tags/_index.md).
   - [Asset links](https://docs.gitlab.com/user/project/release_fields.md#links).
1. Select Create release.

## Creating a release by using a CI/CD job

You can create a release directly as part of the GitLab CI/CD pipeline by using the
[release keyword](by-subject/gitlab/ci/gitlab-ci-yaml.md) in the job definition.
You should likely create a release as one of the last steps in your CI/CD pipeline.

The release is created only if the job processes without error. If the API returns an error during
release creation, the release job fails.

The following links show typical example configurations for creating a release using a CI/CD job:

- [Create a release when a Git tag is created](https://docs.gitlab.com/user/project/release_cicd_examples.md#create-a-release-when-a-git-tag-is-created).
- [Create a release when a commit is merged to the default branch](https://docs.gitlab.com/user/project/release_cicd_examples.md#create-a-release-when-a-commit-is-merged-to-the-default-branch).
- [Create release metadata in a custom script](https://docs.gitlab.com/user/project/release_cicd_examples.md#create-release-metadata-in-a-custom-script).

## Use a custom SSL CA certificate authority

You can use the ADDITIONAL_CA_CERT_BUNDLE CI/CD variable to configure a custom SSL CA certificate authority,
which is used to verify the peer when the glab CLI creates a release through the API using HTTPS with custom certificates.
The ADDITIONAL_CA_CERT_BUNDLE value should contain the
[text representation of the X.509 PEM public-key certificate](https://www.rfc-editor.org/rfc/rfc7468#section-5.1)
or the path/to/file containing the certificate authority.
For example, to configure this value in the .gitlab-ci.yml file, use the following:

```yaml
release:
  variables:
    ADDITIONAL_CA_CERT_BUNDLE: |
        -----BEGIN CERTIFICATE-----
        MIIGqTCCBJGgAwIBAgIQI7AVxxVwg2kch4d56XNdDjANBgkqhkiG9w0BAQsFADCB
        ...
        jWgmPqF3vUbZE0EyScetPJquRFRKIesyJuBFMAs=
        -----END CERTIFICATE-----
  script:
    - echo "Create release"
  release:
    name: 'My awesome release'
    tag_name: '$CI_COMMIT_TAG'
```

The ADDITIONAL_CA_CERT_BUNDLE value can also be configured as a
[custom variable in the UI](by-subject/gitlab/ci/gitlab-ci-variables.md),
either as a file, which requires the path to the certificate, or as a variable,
which requires the text representation of the certificate.

## Create multiple releases in a single pipeline

A pipeline can have multiple release jobs, for example:

```yaml
ios-release:
  script:
    - echo "iOS release job"
  release:
    tag_name: v1.0.0-ios
    description: 'iOS release v1.0.0'

android-release:
  script:
    - echo "Android release job"
  release:
    tag_name: v1.0.0-android
    description: 'Android release v1.0.0'
```
