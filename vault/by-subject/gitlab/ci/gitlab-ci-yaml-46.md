---
title: "CI/CD YAML syntax reference: `release`"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `release`."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-45", "gitlab-ci-yaml-47"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `release`.

## `release`

Use `release` to create a [release](../../user/project/releases/_index.md).

The release job must have access to the [`glab` CLI](https://docs.gitlab.com/cli/),
which must be in the `$PATH`.

If you use the [Docker executor](https://docs.gitlab.com/runner/executors/docker/),
you can use this image from the GitLab container registry: `registry.gitlab.com/gitlab-org/cli:latest`

If you use the [Shell executor](https://docs.gitlab.com/runner/executors/shell/) or similar,
[install `glab` CLI](https://docs.gitlab.com/cli/#install-the-cli) on the server where the runner is registered.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**: The `release` subkeys:

- [`tag_name`](#releasetag_name)
- [`tag_message`](#releasetag_message) (optional)
- [`name`](#releasename) (optional)
- [`description`](#releasedescription)
- [`ref`](#releaseref) (optional)
- [`milestones`](#releasemilestones) (optional)
- [`released_at`](#releasereleased_at) (optional)
- [`assets:links`](#releaseassetslinks) (optional)

**Example of `release` keyword**:

```yaml
release_job:
  stage: release
  image: registry.gitlab.com/gitlab-org/cli:latest
  rules:
    - if: $CI_COMMIT_TAG                  # Run this job when a tag is created manually
  script:
    - echo "Running the release job."
  release:
    tag_name: $CI_COMMIT_TAG
    name: 'Release $CI_COMMIT_TAG'
    description: 'Release created using the CLI.'
```

This example creates a release:

- When you push a Git tag.
- When you add a Git tag in the UI at **Code** > **Tags**.

**Additional details**:

- Release jobs must include the `script` keyword. A release
  job can use the output from script commands. If you don't need the script, you can use a placeholder:

  ```yaml
  script:
    - echo "release job"
  ```

  For more details, see [issue 223856](https://gitlab.com/gitlab-org/gitlab/-/issues/223856), which aims to remove this restriction.

## `release` (cont. 1)

- The `release` section executes after the `script` keyword and before the `after_script`.
- A release is created only if the job's main script succeeds.
- If the release already exists, it is not updated and the job with the `release` keyword fails.
- The `release` keyword uses the [`glab` CLI](https://docs.gitlab.com/cli/) and creates the release with `glab release create`.
  The release is authenticated with the [`CI_JOB_TOKEN`](../jobs/ci_job_token.md) by default.
  If any of these CI/CD variable are defined in the job, `glab` uses that token instead,
  in this order: `GITLAB_TOKEN`, `GITLAB_ACCESS_TOKEN`, or `OAUTH_TOKEN`. These tokens take
  [precedence](https://docs.gitlab.com/cli/authentication/#token-precedence)
  over `CI_JOB_TOKEN` in `glab`'s token resolution. If this token lacks the required API scopes,
  the release can fail with an 401 Unauthorized error.

**Related topics**:

- [CI/CD example of the `release` keyword](../../user/project/releases/_index.md#creating-a-release-by-using-a-cicd-job).
- [Migrate from `release-cli` to `glab` CLI](../../user/project/releases/release_cli.md)
- [Create multiple releases in a single pipeline](../../user/project/releases/_index.md#create-multiple-releases-in-a-single-pipeline).
- [Use a custom SSL CA certificate authority](../../user/project/releases/_index.md#use-a-custom-ssl-ca-certificate-authority).

---

#### `release:tag_name`

Required. The Git tag for the release.

If the tag does not exist in the project yet, it is created at the same time as the release.
New tags use the SHA associated with the pipeline.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

- A tag name.

CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).

**Example of `release:tag_name`**:

To create a release when a new tag is added to the project:
