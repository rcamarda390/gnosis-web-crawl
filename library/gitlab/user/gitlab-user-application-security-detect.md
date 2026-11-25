---
title: "Detect"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/detect
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Detect."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-detect-2.md
---

# Detect

> Source: https://docs.gitlab.com/user/application_security/detect · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Detect.

Detect vulnerabilities in your project's repository and application's behavior throughout the
software development lifecycle.

To help you manage the risk of vulnerabilities during development:

- Security scanners run when you push code changes to a branch.
- You can view details of vulnerabilities detected in the branch. Developers can remediate
  vulnerabilities at this point, fixing them before they reach production.
- Optionally, you can enforce additional approval on [merge requests containing vulnerabilities](https://docs.gitlab.com/project/merge_requests/widgets.md#application-security-scanning). For
  details, see [merge request approval policies](https://docs.gitlab.com/user/policies/merge_request_approval_policies.md).

To help manage vulnerabilities outside development:

- Security scanning can be scheduled or run manually.
- Vulnerabilities detected in the default branch appear in [the vulnerability report](https://docs.gitlab.com/user/vulnerability_report/_index.md). Use this report
  to triage, analyze, and remediate vulnerabilities.

[Security Review Flow](https://docs.gitlab.com/user/security_review.md) analyzes merge requests for business logic
vulnerabilities and complements CI/CD-based security scanning.

## Security scanning

To get the most from security scanning, it's important to understand:

- How to trigger security scanning.
- What aspects of your application or repository are scanned.
- What determines which scanners run.
- How security scanning occurs.

## Triggers

Security scanning in a CI/CD pipeline is triggered by default when changes are pushed to a project's
repository.

You can also run security scanning by:

- [Running a CI/CD pipeline manually](by-subject/gitlab/ci/gitlab-ci-pipelines.md).
- Scheduling security scanning by using a [scan execution policy](https://docs.gitlab.com/user/policies/scan_execution_policies.md).
- For DAST only, running an [on-demand DAST scan manually](https://docs.gitlab.com/user/dast/on-demand_scan.md) or
  [on a schedule](https://docs.gitlab.com/ci/pipelines/schedules.md).
- For SAST only, running a scan by using the [GitLab for VS Code extension](https://docs.gitlab.com/editor_extensions/visual_studio_code/security_scanning.md#perform-sast-scanning).

## Detection coverage

Scan your project's repository and test your application's behavior for vulnerabilities:

- Repository scanning can detect vulnerabilities in your project's repository. Coverage includes
  your application's source code, as well as the libraries and container images it's dependent on.
- Behavioral testing of your application and its API can detect vulnerabilities that occur only at
  runtime.

#### Repository scanning

Your project's repository may contain source code, dependency declarations, and infrastructure
definitions. Repository scanning can detect vulnerabilities in each of these.

Repository scanning tools include:

- Static application security testing (SAST): Analyze source code for vulnerabilities.
- Infrastructure as Code (IaC) scanning: Detect vulnerabilities in your application's infrastructure
  definitions.
- Secret detection: Detect and block secrets from being committed to the repository.
- Dependency scanning: Detect vulnerabilities in your application's dependencies and container
  images.

#### Behavioral testing

Behavioral testing requires a deployable application to test for known vulnerabilities and
unexpected behavior.

Behavioral testing tools include:

- Dynamic application security testing (DAST): Test your application for known attack vectors.
- API security testing: Test your application's API for known attacks and vulnerabilities to input.
- Coverage-guided fuzz testing: Test your application for unexpected behavior.

## Scanner selection

Security scanners are enabled for a project by either:

- Adding the scanner's CI/CD template to the .gitlab-ci.yml file, either directly or by using
  [AutoDevOps](https://docs.gitlab.com/topics/autodevops/_index.md).
- Enforcing the scanner by using a scan execution policy, pipeline execution policy, or
  [compliance framework](https://docs.gitlab.com/compliance/compliance_frameworks/_index.md). This enforcement can be applied directly to the project or inherited from
  the project's parent group.

For more details, see [Security configuration](https://docs.gitlab.com/user/application_security/security_configuration.md).
