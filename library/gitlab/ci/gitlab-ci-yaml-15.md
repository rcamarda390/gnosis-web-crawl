---
title: "CI/CD YAML syntax reference: after_script"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: after_script."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-14.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-16.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: after_script.

## after_script

- Running after_script commands for canceled jobs [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/10158) in GitLab 17.0.

Use after_script to define commands to run last, after a job's before_script and
script sections complete. after_script commands also run when:

- The job is canceled while the before_script or script sections are still running.
- The job fails with failure type of script_failure, but not other failure types.

Job configuration and default configuration does not merge together.
If the pipeline has default:after_script defined, and the job also has after_script,
the job configuration takes precedence and the default configuration is not used.

Keyword type: Job keyword. You can use it only as part of a job or in the
default section.

Supported values: A string or an array of strings, including:

- Single line commands.
- Long commands [split over multiple lines](https://docs.gitlab.com/ci/script.md#split-long-commands).
- [YAML anchors](https://docs.gitlab.com/ci/yaml_optimization.md#yaml-anchors-for-scripts).

CI/CD variables [are supported](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).

Example of after_script:

```yaml
job:
  script:
    - echo "An example script section."
  after_script:
    - echo "Execute this command after the `script` section completes."
```

Additional details:

Scripts you specify in after_script execute in a new shell, separate from any
before_script or script commands. As a result, they:

## after_script (cont. 1)

- Have the current working directory set back to the default (according to the [variables which define how the runner processes Git requests](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md)).
- Don't have access to changes done by commands defined in the before_script or script,
  including:
  - Command aliases and variables exported in script scripts.
  - Changes outside of the working tree (depending on the runner executor), like
    software installed by a before_script or script script.
- Have a separate timeout. This defaults to 5 minutes, and can be configured with the
  [RUNNER_AFTER_SCRIPT_TIMEOUT](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md) variable.
- Don't affect the job's exit code. If the script section succeeds and the
  after_script times out or fails, the job exits with code 0 (Job Succeeded).
- For jobs that time out:
  - after_script commands do not execute by default.
  - You can [configure timeout values](by-subject/gitlab/ci/gitlab-ci-runners-configure-runners.md) to ensure after_script runs by setting appropriate RUNNER_SCRIPT_TIMEOUT and RUNNER_AFTER_SCRIPT_TIMEOUT values that don't exceed the job's timeout.
- Using after_script at the top level, but not in the default section, is [deprecated](https://docs.gitlab.com/ci/deprecated_keywords.md#globally-defined-image-services-cache-before_script-after_script).

Execution timing and file inclusion:

after_script commands execute before cache and artifact upload operations.

- If you configured artifact collection:
  - Files created or modified in after_script are included in artifacts.
  - Changes made in after_script are included in cache uploads.
- Any files that after_script creates or modifies in the specified cache or artifact paths are captured and uploaded. You can use this timing for scenarios like:
  - Generating test reports or coverage data after the main script.
  - Creating summary files or logs.
  - Post-processing build outputs.
