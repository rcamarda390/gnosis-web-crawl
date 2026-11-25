---
title: "CI/CD YAML syntax reference: hooks"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: hooks."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-30.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-32.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: hooks.

## hooks

Use hooks to specify lists of commands to execute on the runner
at certain stages of job execution, like before retrieving the Git repository.

Job configuration and default configuration does not merge together.
If the pipeline has default:hooks defined, and the job also has hooks,
the job configuration takes precedence and the default configuration is not used.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values:

- A hash of hooks and their commands. Available hooks: pre_get_sources_script.

#### hooks:pre_get_sources_script

Use hooks:pre_get_sources_script to specify a list of commands to execute on the runner
before cloning the Git repository and any submodules.
You can use it for example to:

- Adjust the [Git configuration](https://docs.gitlab.com/jobs/job_troubleshooting.md#get_sources-job-section-fails-because-of-an-http2-problem).
- Export [tracing variables](https://docs.gitlab.com/topics/git/troubleshooting_git.md#debug-git-with-traces).

Supported values: An array including:

- Single line commands.
- Long commands [split over multiple lines](https://docs.gitlab.com/ci/script.md#split-long-commands).
- [YAML anchors](https://docs.gitlab.com/ci/yaml_optimization.md#yaml-anchors-for-scripts).

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of hooks:pre_get_sources_script:

```yaml
job1:
  hooks:
    pre_get_sources_script:
      - echo 'hello job1 pre_get_sources_script'
  script: echo 'hello job1 script'
```

Related topics:

- [GitLab Runner configuration](https://docs.gitlab.com/runner/configuration/advanced-configuration/#the-runners-section)

## identity

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com
- Status: Beta

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/142054) in GitLab 16.9 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named google_cloud_support_feature_flag. This feature is in [beta](https://docs.gitlab.com/policy/development_stages_support.md).
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/150472) in GitLab 17.1. Feature flag google_cloud_support_feature_flag removed.

This feature is in [beta](https://docs.gitlab.com/policy/development_stages_support.md).

Use identity to authenticate with third party services using identity federation.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values: An identifier. Supported providers:

- google_cloud: Google Cloud. Must be configured with the [Google Cloud IAM integration](https://docs.gitlab.com/integration/google_cloud_iam.md).

Example of identity:

```yaml
job_with_workload_identity:
  identity: google_cloud
  script:
    - gcloud compute instances list
```

Related topics:

- [Workload Identity Federation](https://docs.cloud.google.com/iam/docs/workload-identity-federation).
- [Google Cloud IAM integration](https://docs.gitlab.com/integration/google_cloud_iam.md).
