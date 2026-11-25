---
title: "Debugging CI/CD pipelines: No pipeline or the wrong type of pipeline runs"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Debugging CI/CD pipelines: No pipeline or the wrong type of pipeline runs."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-debugging.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-3.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-5.md
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging CI/CD pipelines: No pipeline or the wrong type of pipeline runs.

## No pipeline or the wrong type of pipeline runs

Before a pipeline can run, GitLab evaluates all the jobs in the configuration and tries
to add them to all available pipeline types. A pipeline does not run if no jobs are added
to it at the end of the evaluation.

If a pipeline did not run, it's likely that all the jobs had rules or only/except that
blocked them from being added to the pipeline.

If the wrong pipeline type ran, then the rules or only/except configuration should
be checked to make sure the jobs are added to the correct pipeline type. For
example, if a merge request pipeline did not run, the jobs may have been added to
a branch pipeline instead.

It's also possible that your [workflow: rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) configuration
blocked the pipeline, or allowed the wrong pipeline type.

If you are using pull mirroring, you can check the [troubleshooting entry for pull mirroring pipelines](https://docs.gitlab.com/user/project/repository/mirror/troubleshooting.md#pull-mirroring-is-not-triggering-pipelines).

## Pipeline with many jobs fails to start

A Pipeline that has more jobs than the instance's defined [CI/CD limits](https://docs.gitlab.com/administration/cicd/limits.md#maximum-number-of-jobs-in-a-pipeline)
fails to start.

To reduce the number of jobs in a single pipeline, you can split your .gitlab-ci.yml
configuration into more independent [parent-child pipelines](https://docs.gitlab.com/ci/pipelines/pipeline_architectures.md#parent-child-pipelines).

## Pipeline warnings

Pipeline configuration warnings are shown when you:

- [Validate configuration with the CI Lint tool](https://docs.gitlab.com/ci/yaml/lint.md).
- [Manually run a pipeline](by-subject/gitlab/ci/gitlab-ci-pipelines.md).

### Job may allow multiple pipelines to run for a single action warning

When you use [rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) with a when clause without an if
clause, multiple pipelines may run. Usually this occurs when you push a commit to
a branch that has an open merge request associated with it.

To [prevent duplicate pipelines](https://docs.gitlab.com/ci/jobs/job_rules.md#avoid-duplicate-pipelines), use
[workflow: rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) or rewrite your rules to control
which pipelines can run.

## Error: Pipeline creation timed out while evaluating rules

When a pipeline is created, GitLab evaluates the [rules](by-subject/gitlab/ci/gitlab-ci-yaml.md) of every job
defined in the configuration, including jobs that rules exclude from the pipeline.
If this evaluation takes too long, the pipeline fails with a seed_timeout error and this message:

```plaintext
Pipeline creation timed out while evaluating rules.
Pipelines with many jobs defined in the configuration can take longer to evaluate.
```

To resolve this error, reduce the number of jobs defined in the configuration.
For example, remove jobs that rules always exclude, or use fewer
[parallel:matrix](by-subject/gitlab/ci/gitlab-ci-yaml.md) combinations.

On GitLab Self-Managed, administrators can change the timeout with the
GITLAB_CI_PIPELINE_SEED_TIMEOUT_SECONDS [environment variable](https://docs.gitlab.com/administration/environment_variables.md).

## Error: Identity verification is required in order to run CI jobs

- Tier: Free
- Offering: GitLab.com

When using GitLab-hosted runners on GitLab.com with a free plan,
if you see an error message that says Identity verification is required in order to run CI jobs,
you must complete identity verification.

This requirement helps prevent abuse of free compute resources.
Depending on your risk score, you may need to verify your email, phone number, or add a payment method.
For more information, see [identity verification](https://docs.gitlab.com/security/identity_verification.md).

To complete validation:

1. In the alert banner, select.
1. When prompted, follow the identity verification steps.
   You might be required to verify your phone number or add a payment method.
1. Create a new commit or manually trigger a new pipeline.

Alternatively, you can:

- Upgrade to a paid plan.
- Purchase additional compute minutes for your namespace.
- Use project or group runners instead of GitLab-hosted runners.
- Ask your group owner to set up self-managed runners.
