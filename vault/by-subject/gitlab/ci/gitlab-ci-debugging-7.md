---
title: "Debugging CI/CD pipelines: `Failed to pull image` messages (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Debugging CI/CD pipelines: `Failed to pull image` messages (cont. 1)."
relates_to: ["gitlab-ci-debugging", "gitlab-ci-debugging-6"]
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Debugging CI/CD pipelines: `Failed to pull image` messages (cont. 1).

## `Failed to pull image` messages (cont. 1)

These errors might also happen when trying to use a [project access token](../user/project/settings/project_access_tokens.md)
to access images in another project. Project access tokens are scoped to one project,
and therefore cannot access images in other projects. You must use [a different token type](../security/tokens/_index.md)
with wider scope.

#### Random or intermittent `Failed to pull image` errors

You might experience intermittent `Failed to pull image` errors in your CI/CD jobs.

This issue can occur when users have different permissions to access images, combined with how runners cache those images.
Bot users are commonly affected because they often have different permissions than other project members.

For example, your pipeline images might be hosted in a container registry in a different project.
If all users can access both projects, this is not a problem. However, if a user (like a bot user)
cannot access the project hosting the images, they can get `Failed to pull image` errors.

The error becomes intermittent when the runner successfully fetches and caches the image
for a user with permission to access the image. This runner now has the image available
and does not need to access the other project to fetch the image. All users, including users
without access to the other project, can run CI/CD jobs with this image. However, if the runner
has never fetched and cached the image, users without permission to access the image project
get the `Failed to pull image` error.

To resolve this issue, make sure all users that run pipelines, including bot users,
can access the project that hosts the pulled images.

## `Something went wrong on our end` message or `500` error when running a pipeline

You might receive the following pipeline errors:

- A `Something went wrong on our end` message when pushing or creating merge requests.
- A `500` error when using the API to trigger a pipeline.

These errors can happen if records of internal IDs become out of sync after a project is imported.

To resolve this, see the [workaround in issue 352382](https://gitlab.com/gitlab-org/gitlab/-/issues/352382#workaround).

## `config should be an array of hashes` error message

You might see an error similar to the following when using multiple [`!reference` tags](yaml/yaml_optimization.md#reference-tags) in an array:

```plaintext
This GitLab CI configuration is invalid: jobs:my_job_name:parallel:matrix config should be an array of hashes.
```

While the `script`, `rules`, and `stages` keywords support using multiple reference tags, other keywords expecting an array do not.
You can [use nesting to work around this limitation](https://gitlab.com/gitlab-org/gitlab/-/issues/439828#note_1918858137),
or use [YAML anchors](yaml/yaml_optimization.md#anchors) instead.

## Error: `jobs:<job-name> config should contain either a trigger or a needs:pipeline.`

This error can happen when a job in your `.gitlab-ci.yml` uses the `needs` keyword,
but does not use the `script:` or `trigger:` keywords.

Every job must use either the `script` or the `trigger` keywords, so add the appropriate
keyword to any jobs not using either.

## Error: `config contains unknown keys: <key-name>`

You might get an error similar to `<keyword> config contains unknown keys: <key-name>`.

This error message can be caused by several issues:

- A typo in a keyword, for example `imag` (invalid) instead of `image` (valid).
- Incorrect spacing or indentation for a keyword or job.

For example:

```yaml
test-job:
  artifacts:
    path:        # This is a typo, it should be `paths`
      - test
    image: test  # This indentation is incorrect, it should be at the same level as `script`.
  script:
    - echo
```
