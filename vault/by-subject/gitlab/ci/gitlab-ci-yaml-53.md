---
title: "CI/CD YAML syntax reference: `rules` (cont. 5)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `rules` (cont. 5)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-52", "gitlab-ci-yaml-54"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `rules` (cont. 5).

## `rules` (cont. 5)

- Same as `rules:changes`.

**Example of `rules:changes:paths`**:

```yaml
docker-build-1:
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        - Dockerfile

docker-build-2:
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        paths:
          - Dockerfile
```

In this example, both jobs have the same behavior.

---

##### `rules:changes:compare_to`

{{< history >}}

- Support for CI/CD variables [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/369916) in GitLab 17.2.

{{< /history >}}

Use `rules:changes:compare_to` to specify which ref to compare against for changes to the files
listed under [`rules:changes:paths`](#ruleschangespaths).

**Keyword type**: Job keyword. You can use it only as part of a job, and it must be combined with `rules:changes:paths`.

**Supported values**:

- A branch name, like `main`, `branch1`, or `refs/heads/branch1`.
- A tag name, like `tag1` or `refs/tags/tag1`.
- A commit SHA, like `2fg31ga14b`.

CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).

**Example of `rules:changes:compare_to`**:

```yaml
docker build:
  script: docker build -t my-image:$CI_COMMIT_REF_SLUG .
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        paths:
          - Dockerfile
        compare_to: 'refs/heads/branch1'
```

In this example, the `docker build` job is only included when the `Dockerfile` has changed
relative to `refs/heads/branch1` and the pipeline source is a merge request event.

**Additional details**:

## `rules` (cont. 6)

- Using `compare_to` in some situation can cause unexpected results:
  - With [merged results pipelines](../pipelines/merged_results_pipelines.md#troubleshooting),
    because the comparison base is an internal commit that GitLab creates.
  - In a forked project, see [issue 424584](https://gitlab.com/gitlab-org/gitlab/-/issues/424584).

**Related topics**:

- You can use `rules:changes:compare_to` to [skip a job if the branch is empty](../jobs/job_rules.md#skip-jobs-if-the-branch-is-empty).

---

##### `rules:changes:regexp`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/236982) in GitLab 19.2.

{{< /history >}}

Use `rules:changes:regexp` to match changed file paths using a Ruby regular expression
instead of glob patterns.

`regexp:` and `paths:` are mutually exclusive. Use exactly one per `rules:changes` block.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

- A Ruby regular expression string. Maximum length is 255 characters.
  The pattern is matched against each changed file path.
  The rule is satisfied if at least one path matches.

CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).
Variables in the pattern are expanded before the pattern is matched. The 255-character limit
also applies to the expanded pattern.

**Example of `rules:changes:regexp`**:

```yaml
backend-tests:
  script: rspec
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      changes:
        regexp: '\A(?!docs/).*'
```

In this example, `backend-tests` runs when at least one changed file is outside the `docs/` directory.

**Additional details**:
