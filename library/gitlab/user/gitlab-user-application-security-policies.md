---
title: "Policies"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies-2.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies.

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Policies provide security and compliance teams with a way to enforce controls globally in
their organization.

Security teams can ensure:

- Security scanners are enforced in development team pipelines with proper configuration.
- All scan jobs execute without any changes or alterations.
- Proper approvals are provided on merge requests, based on results from those findings.
- Vulnerabilities that are no longer detected are resolved automatically, reducing the workload of
  triaging vulnerabilities.

Compliance teams can enforce:

- Multiple approvers on all merge requests
- Projects settings based on organizational requirements, such as enabling or
  locking merge request settings or repository settings.

The following policy types are available:

- [Scan execution policy](https://docs.gitlab.com/user/application_security/scan_execution_policies.md). Enforce security scans, either as part of the
  pipeline or on a specified schedule.
- [Merge request approval policy](https://docs.gitlab.com/user/application_security/merge_request_approval_policies.md). Enforce project-level settings and
  approval rules based on scan results.
- [Pipeline execution policy](https://docs.gitlab.com/user/application_security/pipeline_execution_policies.md). Enforce CI/CD jobs as part of project pipelines.
  - [Scheduled pipeline execution policy](https://docs.gitlab.com/user/application_security/scheduled_pipeline_execution_policies.md). Enforce custom CI/CD jobs on a scheduled cadence across projects, independent of commit activity.
- [Vulnerability management policy](https://docs.gitlab.com/user/application_security/vulnerability_management_policy.md). Automatically resolve
  vulnerabilities that are no longer detected in the default branch.
- [Dependency firewall policy](https://docs.gitlab.com/user/dependency_firewall/_index.md). Block packages with disallowed
  licenses, high vulnerability risk, or malicious code before a package manager installs them.

## Configure the policy scope

## policy_scope keyword

Use the policy_scope keyword to enforce the policy on only those groups, projects, compliance
frameworks, security attributes, or a combination, that you specify.

To scope a policy by security attributes, enable the security_attributes_policy_scope experiment
in the .gitlab/security-policies/policy.yml file for your security policy project:

```yaml
experiments:
  security_attributes_policy_scope:
    enabled: true
```

You can scope a policy by only the four built-in security attribute categories: business_impact,
application, business_unit, and exposure. You can create custom attribute values in these
categories and scope by those values, but you cannot scope by custom categories.

> [!note]
> The business_impact, application, business_unit, and exposure fields scope the policy by
> [security attributes](https://docs.gitlab.com/user/attributes/_index.md). Security attribute scoping applies
> to scan execution, merge request approval, pipeline execution, and vulnerability management
> policies. It does not apply to dependency firewall policies.
