---
title: "CI/CD YAML syntax reference: release (cont. 1)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: release (cont. 1)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-44.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-46.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: release (cont. 1).

## release (cont. 1)

- The release section executes after the script keyword and before the after_script.
- A release is created only if the job's main script succeeds.
- If the release already exists, it is not updated and the job with the release keyword fails.
- The release keyword uses the [glab CLI](https://docs.gitlab.com/cli/) and creates the release with glab release create.
  The release is authenticated with the [CI_JOB_TOKEN](https://docs.gitlab.com/jobs/ci_job_token.md) by default.
  If any of these CI/CD variable are defined in the job, glab uses that token instead,
  in this order: GITLAB_TOKEN, GITLAB_ACCESS_TOKEN, or OAUTH_TOKEN. These tokens take
  [precedence](https://docs.gitlab.com/cli/authentication/#token-precedence)
  over CI_JOB_TOKEN in glab's token resolution. If this token lacks the required API scopes,
  the release can fail with an 401 Unauthorized error.

Related topics:

- [CI/CD example of the release keyword](by-subject/gitlab/user/gitlab-user-project-releases.md).
- [Migrate from release-cli to glab CLI](https://docs.gitlab.com/user/project/releases/release_cli.md)
- [Create multiple releases in a single pipeline](by-subject/gitlab/user/gitlab-user-project-releases.md).
- [Use a custom SSL CA certificate authority](by-subject/gitlab/user/gitlab-user-project-releases.md).

#### release:tag_name

Required. The Git tag for the release.

If the tag does not exist in the project yet, it is created at the same time as the release.
New tags use the SHA associated with the pipeline.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A tag name.

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of release:tag_name:

To create a release when a new tag is added to the project:

- Use the $CI_COMMIT_TAG CI/CD variable as the tag_name.
- Use rules:if to configure the job to run only for new tags.

## release (cont. 2)

```yaml
job:
  script: echo "Running the release job for the new tag."
  release:
    tag_name: $CI_COMMIT_TAG
    description: 'Release description'
  rules:
    - if: $CI_COMMIT_TAG
```

To create a release and a new tag at the same time, your rules
should not configure the job to run only for new tags. A semantic versioning example:

```yaml
job:
  script: echo "Running the release job and creating a new tag."
  release:
    tag_name: ${MAJOR}_${MINOR}_${REVISION}
    description: 'Release description'
  rules:
    - if: $CI_PIPELINE_SOURCE == "schedule"
```

#### release:tag_message

If the tag does not exist, the newly created tag is annotated with the message specified by tag_message.
If omitted, a lightweight tag is created.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A text string.

Example of release:tag_message:

```yaml
  release_job:
    stage: release
    release:
      tag_name: $CI_COMMIT_TAG
      description: 'Release description'
      tag_message: 'Annotated tag message'
```

#### release:name

The release name. If omitted, it is populated with the value of release: tag_name.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A text string.

Example of release:name:

```yaml
  release_job:
    stage: release
    release:
      name: 'Release $CI_COMMIT_TAG'
```

#### release:description

The long description of the release.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- A string with the long description.
- The path to a file that contains the description.
  - The file location must be relative to the project directory ($CI_PROJECT_DIR).
  - If the file is a symbolic link, it must be in the $CI_PROJECT_DIR.
  - The ./path/to/file and filename can't contain spaces.

Example of release:description:

```yaml
job:
  release:
    tag_name: ${MAJOR}_${MINOR}_${REVISION}
    description: './path/to/CHANGELOG.md'
```
