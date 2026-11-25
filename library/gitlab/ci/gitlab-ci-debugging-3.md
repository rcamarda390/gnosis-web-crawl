---
title: "Debugging CI/CD pipelines: Troubleshoot a failed job with Root Cause Analysis"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Debugging CI/CD pipelines: Troubleshoot a failed job with Root Cause Analysis."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-debugging.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-2.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-4.md
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging CI/CD pipelines: Troubleshoot a failed job with Root Cause Analysis.

## Troubleshoot a failed job with Root Cause Analysis

You can use GitLab Duo Root Cause Analysis in GitLab Duo Chat to [troubleshoot failed CI/CD jobs](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#troubleshoot-failed-cicd-jobs-with-root-cause-analysis).

## Job configuration issues

Many common pipeline issues can be fixed by analyzing the behavior of the rules
or only/except configuration. This configuration is used to [control when jobs are added to a pipeline](https://docs.gitlab.com/ci/jobs/job_control.md).
You shouldn't use these two configurations in the same pipeline, as they behave differently.
It's hard to predict how a pipeline runs with this mixed behavior. rules is the preferred
choice for controlling jobs, as only and except are no longer being actively developed.

If your rules or only/except configuration makes use of [predefined variables](https://docs.gitlab.com/ci/variables/predefined_variables.md)
like CI_PIPELINE_SOURCE, CI_MERGE_REQUEST_ID, you should verify them
as the first troubleshooting step.

## Jobs or pipelines don't run when expected

The rules or only/except keywords are what determine whether or not a job is
added to a pipeline. If a pipeline runs, but a job is not added to the pipeline,
it's usually due to rules or only/except configuration issues.

If a pipeline does not seem to run at all, with no error message, it may also be
due to rules or only/except configuration, or the workflow: rules keyword.

If you are converting from only/except to the rules keyword, you should check
the [rules configuration details](by-subject/gitlab/ci/gitlab-ci-yaml.md) carefully. The behavior
of only/except and rules is different and can cause unexpected behavior when migrating
between the two.

The [common if clauses for rules](https://docs.gitlab.com/ci/jobs/job_rules.md#common-if-clauses-with-predefined-variables)
can be very helpful for examples of how to write rules that behave the way you expect.

If a pipeline contains only jobs in the .pre or .post stages, it does not run.
There must be at least one other job in a different stage.

## Unexpected behavior when .gitlab-ci.yml file contains a byte order mark (BOM)

A [UTF-8 Byte-Order Mark (BOM)](https://en.wikipedia.org/wiki/Byte_order_mark) in
the .gitlab-ci.yml file or other included configuration files can lead to incorrect
pipeline behavior. The byte order mark affects parsing of the file. As a result, some
configuration might be ignored, jobs might be missing, and variables could have the wrong values.
Some text editors could insert a BOM character if configured to do so.

If your pipeline has confusing behavior, you can check for the presence of BOM characters
with a tool capable of displaying them. The pipeline editor cannot display the characters,
so you must use an external tool. See [issue 354026](https://gitlab.com/gitlab-org/gitlab/-/issues/354026)
for more details.

## A job with the changes keyword runs unexpectedly

A common reason a job is added to a pipeline unexpectedly is because the changes
keyword always evaluates to true in certain cases. For example, changes is always
true in certain pipeline types, including scheduled pipelines and pipelines for tags.

The changes keyword is used in combination with [only/except](https://docs.gitlab.com/ci/yaml/deprecated_keywords.md#onlychanges--exceptchanges)
or [rules](by-subject/gitlab/ci/gitlab-ci-yaml.md). It's recommended to only use changes with
if sections in rules or only/except configuration that ensures the job is only added to
branch pipelines or merge request pipelines.

## Two pipelines run at the same time

Two pipelines can run when pushing a commit to a branch that has an open merge request
associated with it. Usually one pipeline is a merge request pipeline, and the other
is a branch pipeline.

This situation is usually caused by the rules configuration, and there are several ways to
[prevent duplicate pipelines](https://docs.gitlab.com/ci/jobs/job_rules.md#avoid-duplicate-pipelines).
