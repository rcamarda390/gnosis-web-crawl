---
title: "CI/CD YAML syntax reference: rules (cont. 4)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: rules (cont. 4)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-50.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-52.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: rules (cont. 4).

## rules (cont. 4)

- Glob patterns are interpreted with Ruby's [File.fnmatch](https://docs.ruby-lang.org/en/master/File.html#method-c-fnmatch)
  with the [flags](https://docs.ruby-lang.org/en/master/File/Constants.html#module-File::Constants-label-Filename+Globbing+Constants+-28File-3A-3AFNM_-2A-29)
  File::FNM_PATHNAME | File::FNM_DOTMATCH | File::FNM_EXTGLOB.
- For performance reasons, GitLab performs a maximum of 50,000 checks against
  changes patterns or file paths. After the 50,000th check, rules with patterned
  globs always match. In other words, the changes rule always assumes a match when
  more than 50,000 files changed, or if there are fewer than 50,000 changed files but
  the changes rules are checked more than 50,000 times.
- A maximum of 50 patterns or file paths can be defined per rules:changes section.
- changes resolves to true if any of the matching files are changed (an OR operation).
- For additional examples, see [Specify when jobs run with rules](https://docs.gitlab.com/jobs/job_rules.md).
- You can use the $ character for both variables and paths. For example, if the
  $VAR variable exists, its value is used. If it does not exist, the $ is interpreted
  as being part of a path.
- Do not use ./, double slashes (//), or any other kind of relative path.
  Paths are matched with exact string comparison, they are not evaluated like in a shell.

Related topics:

- [Jobs or pipelines can run unexpectedly when using rules: changes](https://docs.gitlab.com/jobs/job_troubleshooting.md#jobs-or-pipelines-run-unexpectedly-when-using-changes).

##### rules:changes:paths

Use rules:changes to specify that a job only be added to a pipeline when specific
files are changed, and use rules:changes:paths to specify the files.

rules:changes:paths is the same as using rules:changes without
any subkeys. All additional details and related topics are the same.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- Same as rules:changes.

Example of rules:changes:paths:

## rules (cont. 5)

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

##### rules:changes:compare_to

- Support for CI/CD variables [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/369916) in GitLab 17.2.

Use rules:changes:compare_to to specify which ref to compare against for changes to the files
listed under rules:changes:paths.

Keyword type: Job keyword. You can use it only as part of a job, and it must be combined with rules:changes:paths.

Supported values:

- A branch name, like main, branch1, or refs/heads/branch1.
- A tag name, like tag1 or refs/tags/tag1.
- A commit SHA, like 2fg31ga14b.

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of rules:changes:compare_to:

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

In this example, the docker build job is only included when the Dockerfile has changed
relative to refs/heads/branch1 and the pipeline source is a merge request event.

Additional details:

- Using compare_to in some situation can cause unexpected results:
  - With [merged results pipelines](https://docs.gitlab.com/pipelines/merged_results_pipelines.md#troubleshooting),
    because the comparison base is an internal commit that GitLab creates.
  - In a forked project, see [issue 424584](https://gitlab.com/gitlab-org/gitlab/-/issues/424584).

Related topics:
