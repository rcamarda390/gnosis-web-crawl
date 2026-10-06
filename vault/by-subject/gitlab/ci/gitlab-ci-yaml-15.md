---
title: "CI/CD YAML syntax reference: `spec` (cont. 8)"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use CI/CD YAML syntax reference: `spec` (cont. 8)."
relates_to: ["gitlab-ci-yaml", "gitlab-ci-yaml-14", "gitlab-ci-yaml-16"]
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CI/CD YAML syntax reference: `spec` (cont. 8).

## `spec` (cont. 8)

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/588286) in GitLab 18.10.

{{< /history >}}

Use `spec:description` to provide a short description of the component. The description
is displayed in the CI/CD Catalog on the component details page, above the inputs table.

**Keyword type**: Header keyword. `spec` must be declared at the top of the configuration file,
in a header section.

**Supported values**: A string describing the component.

**Example of `spec:description`**:

```yaml
spec:
  description: "A description of the component visible to users in the CI/CD Catalog."
  inputs:
    stage:
      default: test
---
scan-job:
  stage: $[[ inputs.stage ]]
  script: ./run-scan.sh
```

---

## Job keywords

The following topics explain how to use keywords to configure CI/CD pipelines.

---

## `after_script`

{{< history >}}

- Running `after_script` commands for canceled jobs [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/10158) in GitLab 17.0.

{{< /history >}}

Use `after_script` to define an array of commands to run last, after a job's `before_script` and
`script` sections complete. `after_script` commands also run when:

- The job is canceled while the `before_script` or `script` sections are still running.
- The job fails with failure type of `script_failure`, but not [other failure types](#retrywhen).

Job configuration and default configuration does not merge together.
If the pipeline has [`default:after_script`](#default) defined, and the job also has `after_script`,
the job configuration takes precedence and the default configuration is not used.

**Keyword type**: Job keyword. You can use it only as part of a job or in the
[`default` section](#default).

**Supported values**: An array including:

- Single line commands.
- Long commands [split over multiple lines](script.md#split-long-commands).
- [YAML anchors](yaml_optimization.md#yaml-anchors-for-scripts).

CI/CD variables [are supported](../variables/where_variables_can_be_used.md#gitlab-ciyml-file).

**Example of `after_script`**:

```yaml
job:
  script:
    - echo "An example script section."
  after_script:
    - echo "Execute this command after the `script` section completes."
```

**Additional details**:

Scripts you specify in `after_script` execute in a new shell, separate from any
`before_script` or `script` commands. As a result, they:

## `after_script` (cont. 1)

- Have the current working directory set back to the default (according to the [variables which define how the runner processes Git requests](../runners/configure_runners.md#configure-runner-behavior-with-variables)).
- Don't have access to changes done by commands defined in the `before_script` or `script`,
  including:
  - Command aliases and variables exported in `script` scripts.
  - Changes outside of the working tree (depending on the runner executor), like
    software installed by a `before_script` or `script` script.
- Have a separate timeout. This defaults to 5 minutes, and can be configured with the
  [`RUNNER_AFTER_SCRIPT_TIMEOUT`](../runners/configure_runners.md#set-script-and-after_script-timeouts) variable.
- Don't affect the job's exit code. If the `script` section succeeds and the
  `after_script` times out or fails, the job exits with code `0` (`Job Succeeded`).
- For jobs that time out:
  - `after_script` commands do not execute by default.
  - You can [configure timeout values](../runners/configure_runners.md#ensuring-after_script-execution) to ensure `after_script` runs by setting appropriate `RUNNER_SCRIPT_TIMEOUT` and `RUNNER_AFTER_SCRIPT_TIMEOUT` values that don't exceed the job's timeout.
- Using `after_script` at the top level, but not in the `default` section, is [deprecated](deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

**Execution timing and file inclusion**:

`after_script` commands execute before cache and artifact upload operations.
