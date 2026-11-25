---
title: "Get started securing your application: Step 5: Schedule future scanning jobs"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/get-started-security
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started securing your application: Step 5: Schedule future scanning jobs."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-get-started-security.md
---

# Get started securing your application

> Source: https://docs.gitlab.com/user/application_security/get-started-security · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started securing your application: Step 5: Schedule future scanning jobs.

## Step 5: Schedule future scanning jobs

Enforce scheduled security scanning jobs by using a scan execution policy.
These scheduled jobs run independently from any other security scans you
might have defined in a compliance framework pipeline or in the project's .gitlab-ci.yml file.

Scheduled scans are most useful for projects or important branches with
low development activity and where pipeline scans are infrequent.

For more information, see:

- [Scan execution policy](https://docs.gitlab.com/user/application_security/policies/scan_execution_policies.md)
- [Container scans](https://docs.gitlab.com/user/application_security/container_scanning/_index.md)
- [Operational container scanning](https://docs.gitlab.com/user/clusters/agent/vulnerabilities.md)

## Step 6: Limit new vulnerabilities

To enforce required scan types and ensure separation of duties between security and engineering,
use scan execution policies.

To limit new vulnerabilities from being merged into your default branch,
create a merge request approval policy.

After you've gotten familiar with how scanning works, you can then choose to:

- Follow the same steps to enable scanning in more projects.
- Enforce scanning across more of your projects at once.

For more information, see:

- [Scan execution policies](https://docs.gitlab.com/user/application_security/policies/scan_execution_policies.md)
- [Merge request approval policy](by-subject/gitlab/user/gitlab-user-application-security-policies.md)

## Step 7: Continue scanning for new vulnerabilities

Over time, you want to ensure new vulnerabilities are not introduced.

- To surface newly discovered vulnerabilities that already exist in your repository,
  run regular dependency and container scans.
- To scan container images in your production cluster for security vulnerabilities,
  enable operational container scanning.
- Enable other scan types, like SAST, DAST, or fuzz testing.
- To allow for DAST and Web API fuzzing on ephemeral test environments,
  consider enabling review apps.

For more information, see:

- [SAST](https://docs.gitlab.com/user/application_security/sast/_index.md)
- [DAST](https://docs.gitlab.com/user/application_security/dast/_index.md)
- [Fuzz testing](https://docs.gitlab.com/user/application_security/coverage_fuzzing/_index.md)
- [Web API fuzzing](https://docs.gitlab.com/user/application_security/api_fuzzing/_index.md)
- [Review apps](https://docs.gitlab.com/ci/review_apps/_index.md)
