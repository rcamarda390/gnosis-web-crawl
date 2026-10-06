---
title: "CI/CD YAML syntax reference: `trigger` (cont. 2)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `trigger` (cont. 2)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-66", "gitlab-ci-yaml-68"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `trigger` (cont. 2).

## `trigger` (cont. 2)

Use `trigger:inputs` to set the [inputs](../inputs/_index.md) for a multi-project pipeline
when the downstream pipeline configuration uses [`spec:inputs`](#specinputs).

**Example of `trigger:inputs`**:

```yaml
trigger:
  - project: 'my-group/my-project'
    inputs:
      website: "My website"
```

---

#### `trigger:include`

Use `trigger:include` to declare that a job is a "trigger job" which starts a
[child pipeline](../pipelines/downstream_pipelines.md#parent-child-pipelines).

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

- The path to the child pipeline's configuration file.

Support for CI/CD variables in the path is limited, see
[Variable in a `trigger:include` path is empty or has an unexpected value](../pipelines/downstream_pipelines_troubleshooting.md#variable-in-a-triggerinclude-path-is-empty-or-has-an-unexpected-value). Consider using [inputs](../inputs/_index.md) instead.

**Example of `trigger:include`**:

```yaml
trigger-child-pipeline:
  trigger:
    include: path/to/child-pipeline.gitlab-ci.yml
```

**Additional details**:

Use:

- `trigger:include:artifact` to trigger a [dynamic child pipeline](../pipelines/downstream_pipelines.md#dynamic-child-pipelines).
- `trigger:include:inputs` to set the [inputs](../inputs/_index.md) when the downstream pipeline configuration
  uses [`spec:inputs`](#specinputs).
- `trigger:include:local` for a path to a child pipeline configuration file when:
  - Combining [multiple child pipeline configuration files](../pipelines/downstream_pipelines.md#combine-multiple-child-pipeline-configuration-files).
  - Combined with `trigger:include:inputs` to pass inputs to the child pipeline. For example:

    ```yaml
    staging-job:
      trigger:
        include:
          - local: path/to/child-pipeline.yml
            inputs:
              environment: staging
    ```

## `trigger` (cont. 3)

- `trigger:include:project` to trigger a child pipeline [with a configuration file in a different project](../pipelines/downstream_pipelines.md#use-a-child-pipeline-configuration-file-in-a-different-project).
  If the file contains additional [`include`](#include) entries, GitLab looks for the files
  in the project running the pipeline, not the project hosting the file.
- `trigger:include:template` to trigger a child pipeline with a CI/CD template.

**Related topics**:

- [Child pipeline configuration examples](../pipelines/downstream_pipelines.md#trigger-a-downstream-pipeline-from-a-job-in-the-gitlab-ciyml-file).

---

#### `trigger:include:inputs`

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/519963) in GitLab 17.11.

{{< /history >}}

Use `trigger:include:inputs` to set the [inputs](../inputs/_index.md) for a child pipeline
when the downstream pipeline configuration uses [`spec:inputs`](#specinputs).

**Example of `trigger:inputs`**:

```yaml
trigger-job:
  trigger:
    include:
      - local: path/to/child-pipeline.yml
        inputs:
          website: "My website"
```

---

#### `trigger:project`

Use `trigger:project` to declare that a job is a "trigger job" which starts a
[multi-project pipeline](../pipelines/downstream_pipelines.md#multi-project-pipelines).

By default, the multi-project pipeline triggers for the default branch. Use `trigger:branch`
to specify a different branch.

**Keyword type**: Job keyword. You can use it only as part of a job.

**Supported values**:

- The path to the downstream project. CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file)
  but not [job-only variables](../variables/predefined_variables.md#variable-availability).

**Example of `trigger:project`**:

```yaml
trigger-multi-project-pipeline:
  trigger:
    project: my-group/my-project
```

**Example of `trigger:project` for a different branch**:
