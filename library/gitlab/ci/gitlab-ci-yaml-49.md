---
title: "CI/CD YAML syntax reference: rules"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/yaml
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use CI/CD YAML syntax reference: rules."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-yaml.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-48.md
  - by-subject/gitlab/ci/gitlab-ci-yaml-50.md
---

# CI/CD YAML syntax reference

> Source: https://docs.gitlab.com/ci/yaml · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CI/CD YAML syntax reference: rules.

## rules

Use rules to include or exclude jobs in pipelines.

Rules are evaluated when the pipeline is created, and evaluated in order. When a match is found,
no more rules are checked and the job is either included or excluded from the pipeline
depending on the configuration. If no rules match, the job is not added to the pipeline.

rules accepts an array of rules. Each rules must have at least one of:

- if
- changes
- exists
- when

Rules can also optionally be combined with:

- allow_failure
- needs
- variables
- interruptible

You can combine multiple keywords together for [complex rules](https://docs.gitlab.com/jobs/job_rules.md#complex-rules).

The job is added to the pipeline:

- If an if, changes, or exists rule matches, and is configured with when: on_success (default if not defined),
  when: delayed, or when: always.
- If a rule is reached that is only when: on_success, when: delayed, or when: always.

The job is not added to the pipeline:

- If no rules match.
- If a rule matches and has when: never.

For additional examples, see [Specify when jobs run with rules](https://docs.gitlab.com/jobs/job_rules.md).

#### rules:if

Use rules:if clauses to specify when to add a job to a pipeline:

- If an if statement is true, add the job to the pipeline.
- If an if statement is true, but it's combined with when: never, do not add the job to the pipeline.
- If an if statement is false, check the next rules item (if any more exist).

if clauses are evaluated:

- Based on the values of [CI/CD variables](by-subject/gitlab/ci/gitlab-ci-variables.md) or [predefined CI/CD variables](https://docs.gitlab.com/variables/predefined_variables.md),
  with [some exceptions](https://docs.gitlab.com/variables/where_variables_can_be_used.md#gitlab-ciyml-file).
- In order, following rules execution flow.

Inconsistent rules between jobs can lead to unexpected behavior, though workflow rules can help mitigate this problem.
For example, it's possible to accidentally configure jobs that cause [duplicate pipelines](https://docs.gitlab.com/jobs/job_rules.md#avoid-duplicate-pipelines).

## rules (cont. 1)

Keyword type: Job-specific and pipeline-specific. You can use it as part of a job
to configure the job behavior, or with workflow to configure the pipeline behavior.

Supported values:

- A [CI/CD variable expression](https://docs.gitlab.com/jobs/job_rules.md#cicd-variable-expressions).

Example of rules:if:

```yaml
job:
  script: echo "Hello, Rules!"
  rules:
    - if: $CI_MERGE_REQUEST_SOURCE_BRANCH_NAME =~ /^feature/ && $CI_MERGE_REQUEST_TARGET_BRANCH_NAME != $CI_DEFAULT_BRANCH
      when: never
    - if: $CI_MERGE_REQUEST_SOURCE_BRANCH_NAME =~ /^feature/
      when: manual
      allow_failure: true
    - if: $CI_MERGE_REQUEST_SOURCE_BRANCH_NAME
```

Additional details:

- You cannot use [nested variables](https://docs.gitlab.com/variables/where_variables_can_be_used.md#nested-variable-expansion)
  with if. See [issue 327780](https://gitlab.com/gitlab-org/gitlab/-/issues/327780) for more details.
- If a rule matches and has no when defined, the rule uses the when
  defined for the job, which defaults to on_success if not defined.
- You can mix when at the job-level with when in rules.
  when configuration in rules takes precedence over when at the job-level.
- Unlike variables in [script](https://docs.gitlab.com/variables/job_scripts.md)
  sections, variables in rules expressions are always formatted as $VARIABLE.
  - You can use rules:if with include to [conditionally include other configuration files](https://docs.gitlab.com/ci/includes.md#use-rules-with-include).
- CI/CD variables on the right side of =~ and !~ expressions are [evaluated as regular expressions](https://docs.gitlab.com/jobs/job_rules.md#store-a-regular-expression-in-a-variable).

Related topics:

- [Common if expressions for rules](https://docs.gitlab.com/jobs/job_rules.md#common-if-clauses-with-predefined-variables).
- [Use rules to run merge request pipelines](https://docs.gitlab.com/pipelines/merge_request_pipelines.md#configure-merge-request-pipelines).

#### rules:changes

Use rules:changes to specify when to add a job to a pipeline by checking for changes
to specific files.
