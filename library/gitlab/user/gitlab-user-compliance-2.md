---
title: "Compliance features for users: Policy management"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/compliance
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Compliance features for users: Policy management."
relates_to:
  - by-subject/gitlab/user/gitlab-user-compliance.md
  - by-subject/gitlab/user/gitlab-user-compliance-3.md
---

# Compliance features for users

> Source: https://docs.gitlab.com/user/compliance · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Compliance features for users: Policy management.

## Policy management

Organizations have unique policy requirements, either due to organizational
standards or mandates from regulatory bodies. The following features help you
define rules and policies to adhere to workflow requirements, separation of duties,
and secure supply chain best practices:

| Feature                                                                                                                                                                                                                                                                | Instances                            | Groups                               | Projects                             | Description |
|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------|:-------------------------------------|:-------------------------------------|:------------|
| [Granular user roles<br/>and flexible permissions](https://docs.gitlab.com/permissions.md) | Yes | Yes | Yes | Manage access and permissions with five different user roles and settings for external users. Set permissions according to people's role, rather than either read or write access to a repository. Don't share the source code with people that only need access to the issue tracker. |
| [Merge request approvals](https://docs.gitlab.com/project/merge_requests/approvals/_index.md) | Yes | Yes | Yes | Configure approvals required for merge requests. |
| [Push rules](https://docs.gitlab.com/project/repository/push_rules.md) | Yes | Yes | Yes | Control pushes to your repositories. |

## Policy management (cont. 1)

| Feature                                                                                                                                                                                                                                                                | Instances                            | Groups                               | Projects                             | Description |
|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-------------------------------------|:-------------------------------------|:-------------------------------------|:------------|
| Separation of duties using<br/>[protected branches](https://docs.gitlab.com/project/repository/branches/protected.md#require-code-owner-approval) and<br/>[custom CI/CD configuration paths](https://docs.gitlab.com/ci/pipelines/settings.md#specify-a-custom-cicd-configuration-file) | No | No | Yes | Leverage the GitLab cross-project YAML configurations to define deployers of code and developers of code. See how to use this setup to define these roles in the [Separation of Duties deploy project](https://gitlab.com/guided-explorations/separation-of-duties-deploy/blob/master/README.md) and the [Separation of Duties project](https://gitlab.com/guided-explorations/separation-of-duties/blob/master/README.md). |
| [Security policies](by-subject/gitlab/user/gitlab-user-application-security-policies.md) | Yes | Yes | Yes | Configure customizable policies that require merge request approval based on policy rules, or enforce security scanners to execute in project pipelines for compliance requirements. Policies can be enforced granularly against specific projects, or all projects in a group or subgroup. |
