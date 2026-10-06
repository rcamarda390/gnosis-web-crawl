---
title: "Detect: Security scanning process"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/detect
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Detect: Security scanning process."
relates_to: ["gitlab-user-application-security-detect"]
---

# Detect

> Source: https://docs.gitlab.com/user/application_security/detect · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Detect: Security scanning process.

## Security scanning process

The security scanning process is:

1. According to the CI/CD job criteria, those scanners that are enabled and intended to run in a
   pipeline run as separate jobs.

   Each successful job outputs one or more security reports as job artifacts. These reports contain
   details of all vulnerabilities detected in the branch, regardless of whether they were previously
   found, dismissed, or new.
1. Each security report is processed, including [validation](security_report_validation.md) and
   [deduplication](vulnerability_deduplication.md).
1. When all jobs finish, including manual jobs, you can download or view the results.

For more details on the output of security scanning, see
[Security scanning results](security_scanning_results.md).

#### CI/CD security job criteria

Security scanning jobs in a CI/CD pipeline are determined by the following criteria:

1. Inclusion of security scanning templates

   The selection of security scanning jobs is first determined by which templates are included or
   enforced by a policy or compliance framework.

   Security scanning runs by default in branch pipelines. To run security scanning in merge request
   pipelines you must specifically [enable it](security_configuration.md#use-security-scanning-tools-with-merge-request-pipelines).
1. Evaluation of rules

   Each template has defined [rules](../../../ci/yaml/_index.md#rules) which determine if the
   analyzer is run.

   For example, some analyzers run only if files of a specific type are detected in the
   repository.
1. Analyzer logic

   If the template's rules dictate that the job is to be run, a job is created in the pipeline stage
   specified in the template. However, each analyzer has its own logic which determines if the
   analyzer itself is to be run.

   For example, if dependency scanning doesn't detect supported files at the default depth, the
   analyzer is not run and no artifacts are output.

## Security scanning process (cont. 1)

Jobs pass if they complete a scan, even if they don't find vulnerabilities. The only exception is
coverage fuzzing, which fails if it identifies findings. All jobs are permitted to fail so that
they don't fail the entire pipeline. Don't change the job
[`allow_failure` setting](../../../ci/yaml/_index.md#allow_failure) because that fails the entire
pipeline.

## Data privacy

GitLab processes the source code and performs analysis locally on the GitLab Runner. No data is
transmitted outside GitLab infrastructure (server and runners).

Security analyzers access the internet only to download the latest sets of signatures, rules, and
patches. If you prefer the scanners do not access the internet, consider using an
[offline environment](../offline_deployments/_index.md).
