---
title: "CI/CD YAML syntax reference: trigger (cont. 3)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: trigger (cont. 3)."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-64.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-66.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: trigger (cont. 3).

## trigger (cont. 3)

- trigger:include:project to trigger a child pipeline [with a configuration file in a different project](https://docs.gitlab.com/pipelines/downstream_pipelines.md#use-a-child-pipeline-configuration-file-in-a-different-project).
  If the file contains additional include entries, GitLab looks for the files
  in the project running the pipeline, not the project hosting the file.
- trigger:include:template to trigger a child pipeline with a CI/CD template.

Related topics:

- [Child pipeline configuration examples](https://docs.gitlab.com/pipelines/downstream_pipelines.md#trigger-a-downstream-pipeline-from-a-job-in-the-gitlab-ciyml-file).

#### trigger:include:component

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/109154) in GitLab 15.9 [with a flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ci_include_components. Disabled by default.
- [Feature flag ci_include_components removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/128617) in GitLab 16.3.

Use trigger:include:component to trigger a child pipeline with a
[CI/CD component](by-subject/gitlab/ci/gitlab-ci-components.md) as its configuration.

Supported values: The full address of the CI/CD component, formatted as
<fully-qualified-domain-name>/<project-path>/<component-name>@<specific-version>.

Example of trigger:include:component:

```yaml
trigger-job:
  trigger:
    include:
      - component: $CI_SERVER_FQDN/my-org/deploy-components/deploy@1.0
        inputs:
          environment: staging
```

Additional details:

- Use inputs to set the component's spec:inputs.
- The same access rules as include:component apply.

#### trigger:include:inputs

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/519963) in GitLab 17.11.

Use trigger:include:inputs to set the [inputs](by-subject/gitlab/ci/gitlab-ci-inputs.md) for a child pipeline
when the downstream pipeline configuration uses spec:inputs.

Example of trigger:inputs:

## trigger (cont. 4)

```yaml
trigger-job:
  trigger:
    include:
      - local: path/to/child-pipeline.yml
        inputs:
          website: "My website"
```

#### trigger:project

Use trigger:project to declare that a job is a "trigger job" which starts a
[multi-project pipeline](https://docs.gitlab.com/pipelines/downstream_pipelines.md#multi-project-pipelines).

By default, the multi-project pipeline triggers for the default branch. Use trigger:branch
to specify a different branch.

Keyword type: Job keyword. You can use it only as part of a job.

Supported values:

- The path to the downstream project. CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file)
  but not [job-only variables](https://docs.gitlab.com/variables/predefined_variables.md#variable-availability).

Example of trigger:project:

```yaml
trigger-multi-project-pipeline:
  trigger:
    project: my-group/my-project
```

Example of trigger:project for a different branch:

```yaml
trigger-multi-project-pipeline:
  trigger:
    project: my-group/my-project
    branch: development
```

Related topics:

- [Multi-project pipeline configuration examples](https://docs.gitlab.com/pipelines/downstream_pipelines.md#trigger-a-downstream-pipeline-from-a-job-in-the-gitlab-ciyml-file).
- To run a pipeline for a specific branch, tag, or commit, you can also use a [trigger token](https://docs.gitlab.com/triggers/_index.md)
  to authenticate with the [pipeline triggers API](https://docs.gitlab.com/api/pipeline_triggers.md).
  The trigger token is different than the trigger keyword.

#### trigger:strategy

- strategy:mirror option [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/431882) in GitLab 18.2.

Use trigger:strategy to force the trigger job to wait for the downstream pipeline to complete
before it is marked as success.

This behavior is different than the default, which is for the trigger job to be marked as
success as soon as the downstream pipeline is created.

This setting makes your pipeline execution linear rather than parallel.

Supported values:
