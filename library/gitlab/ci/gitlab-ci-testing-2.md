---
title: "Test with GitLab CI/CD: Security reports"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/testing
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Test with GitLab CI/CD: Security reports."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-testing.md
---

# Test with GitLab CI/CD

> Source: https://docs.gitlab.com/ci/testing · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Test with GitLab CI/CD: Security reports.

## Security reports

- Tier: Ultimate

You can generate [security reports](by-subject/gitlab/user/gitlab-user-application-security.md) by scanning your project for vulnerabilities:

| Feature                                                                                       | Description |
| --------------------------------------------------------------------------------------------- | ----------- |
| [Container scanning](https://docs.gitlab.com/user/application_security/container_scanning/_index.md)            | Scan Docker images for vulnerabilities. |
| [Dynamic application security testing (DAST)](https://docs.gitlab.com/user/application_security/dast/_index.md) | Scan running web applications for vulnerabilities. |
| [Dependency scanning](https://docs.gitlab.com/user/application_security/dependency_scanning/_index.md)          | Scan dependencies for vulnerabilities. |
| [Static application security testing (SAST)](https://docs.gitlab.com/user/application_security/sast/_index.md)  | Scan source code for vulnerabilities. |
