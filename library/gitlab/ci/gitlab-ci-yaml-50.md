---
title: "CI/CD YAML syntax reference: rules (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: rules (cont. 2)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-49.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-51.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: rules (cont. 2).

## rules (cont. 2)

For new branch pipelines or when there is no Git push event, rules: changes always evaluates to true
and the job always runs. Pipelines like tag pipelines, scheduled pipelines,
and manual pipelines, all do not have a Git push event associated with them.
To cover these cases, use rules: changes: compare_to to specify
the branch to compare against the pipeline ref.

If you do not use compare_to, you should use rules: changes only with [branch pipelines](https://docs.gitlab.com/pipelines/pipeline_types.md#branch-pipeline)
or [merge request pipelines](https://docs.gitlab.com/pipelines/merge_request_pipelines.md).
However, rules: changes still evaluates to true when creating a new branch. With:

- Merge request pipelines, rules:changes compares the changes with the target MR branch.
- Branch pipelines, rules:changes compares the changes with the previous commit on the branch.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

An array including any number of:

- Paths to files. The file paths can include [CI/CD variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
- Wildcard paths for:
  - Single directories, for example path/to/directory/*.
  - A directory and all its subdirectories, for example path/to/directory//*.
- Wildcard [glob](https://en.wikipedia.org/wiki/Glob_(programming)) paths for all files
  with the same extension or multiple extensions, for example *.md or path/to/directory/*.{rb,py,sh}.
  Paths that start with * must be wrapped in double quotes (").
- Wildcard paths to files in the root directory, or all directories, wrapped in double quotes.
  For example "*.json" or "/*.json".

Example of rules:changes:

## rules (cont. 3)

```yaml
docker build:
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        - Dockerfile
      when: manual
      allow_failure: true

docker build alternative:
  variables:
    DOCKERFILES_DIR: 'path/to/dockerfiles'
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        - $DOCKERFILES_DIR/**/*
```

In this example:

- If the pipeline is a merge request pipeline, check Dockerfile and the files in
  $DOCKERFILES_DIR//* for changes.
- If Dockerfile has changed, add the job to the pipeline as a manual job, and the pipeline
  continues running even if the job is not triggered (allow_failure: true).
- If a file in $DOCKERFILES_DIR//* has changed, add the job to the pipeline.
- If no listed files have changed, do not add either job to any pipeline (same as when: never).

Additional details:
