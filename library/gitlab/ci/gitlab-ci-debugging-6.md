---
title: "Debugging CI/CD pipelines: Failed to pull image messages"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Debugging CI/CD pipelines: Failed to pull image messages."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-debugging.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-5.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-7.md
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging CI/CD pipelines: Failed to pull image messages.

## Failed to pull image messages

A runner might return a Failed to pull image message when trying to pull a container image
in a CI/CD job.

The runner authenticates with a [CI/CD job token](https://docs.gitlab.com/ci/jobs/ci_job_token.md)
when fetching a container image defined with [image](by-subject/gitlab/ci/gitlab-ci-yaml.md)
from another project's container registry.

If the job token settings prevent access to the other project's container registry,
the runner returns an error message.

For example:

- ```plaintext
  WARNING: Failed to pull image with policy "always": Error response from daemon: pull access denied for registry.example.com/path/to/project, repository does not exist or may require 'docker login': denied: requested access to the resource is denied
  ```

- ```plaintext
  WARNING: Failed to pull image with policy "": image pull failed: rpc error: code = Unknown desc = failed to pull and unpack image "registry.example.com/path/to/project/image:v1.2.3": failed to resolve reference "registry.example.com/path/to/project/image:v1.2.3": pull access denied, repository does not exist or may require authorization: server message: insufficient_scope: authorization failed
  ```

These errors can happen if the following are both true:

- The [](https://docs.gitlab.com/ci/jobs/ci_job_token.md#control-job-token-access-to-your-project)
  is enabled in the private project hosting the image.
- The job attempting to fetch the image is running in a project that is not listed in
  the private project's allowlist.

To resolve this issue, add any project with CI/CD jobs that fetch images from the container
registry to the target project's [job token allowlist](https://docs.gitlab.com/ci/jobs/ci_job_token.md#add-a-group-or-project-to-the-job-token-allowlist).

## Failed to pull image messages (cont. 1)

These errors might also happen when trying to use a [project access token](https://docs.gitlab.com/user/project/settings/project_access_tokens.md)
to access images in another project. Project access tokens are scoped to one project,
and therefore cannot access images in other projects. You must use [a different token type](https://docs.gitlab.com/security/tokens/_index.md)
with wider scope.

#### Random or intermittent Failed to pull image errors

You might experience intermittent Failed to pull image errors in your CI/CD jobs.

This issue can occur when users have different permissions to access images, combined with how runners cache those images.
Bot users are commonly affected because they often have different permissions than other project members.

For example, your pipeline images might be hosted in a container registry in a different project.
If all users can access both projects, this is not a problem. However, if a user (like a bot user)
cannot access the project hosting the images, they can get Failed to pull image errors.

The error becomes intermittent when the runner successfully fetches and caches the image
for a user with permission to access the image. This runner now has the image available
and does not need to access the other project to fetch the image. All users, including users
without access to the other project, can run CI/CD jobs with this image. However, if the runner
has never fetched and cached the image, users without permission to access the image project
get the Failed to pull image error.

To resolve this issue, make sure all users that run pipelines, including bot users,
can access the project that hosts the pulled images.

## Something went wrong on our end message or 500 error when running a pipeline

You might receive the following pipeline errors:

- A Something went wrong on our end message when pushing or creating merge requests.
- A 500 error when using the API to trigger a pipeline.

These errors can happen if records of internal IDs become out of sync after a project is imported.

To resolve this, see the [workaround in issue 352382](https://gitlab.com/gitlab-org/gitlab/-/issues/352382#workaround).
