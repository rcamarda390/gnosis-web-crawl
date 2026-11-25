---
title: "Policies: Push rules"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: Push rules."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-4.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-6.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: Push rules.

## Push rules

In GitLab 17.3 and earlier, if you use push rules to
[validate branch names](https://docs.gitlab.com/project/repository/push_rules.md#validate-branch-names)
ensure they allow creation of branches with the prefix update-policy-. This branch naming prefix
is used when a security policy is created or amended. For example, update-policy-1659094451, where
1659094451 is the timestamp. If push rules block the creation of the branch the following error
occurs:

```plaintext
Branch name `update-policy-<timestamp>` does not follow the pattern `<branch_name_regex>`.
```

In GitLab 17.4 and later, security policy
projects are excluded from push rules that enforce branch name validation.

## Security policy projects

To prevent the exposure of sensitive information that was intended to remain private in your security policy project, when you link security policy projects to other projects:

- Don't include sensitive content in your security policy projects.
- Before linking a private security policy project, review the member list of the target project to ensure all members should have access to your policy content.
- Evaluate the visibility settings of target projects.
- Use [security policy management](https://docs.gitlab.com/compliance/audit_event_types.md#security-policy-management) audit logs to monitor project linking.

These recommendations prevent sensitive information exposure for the following reasons:

- Shared visibility: When a private security project is linked to another project, users with access to the Security Policies page of the linked project can view the contents of the .gitlab/security-policies/policy.yml file. This includes linking a private security policy project to a public project, which can expose the policy contents to anyone who can access the public project.
- Access control: All members of the project to which a private security project is linked can view the policy file on the Policy page, even if they don't have access to the original private repository.

## Security and compliance controls

Project maintainers can create policies for projects that interfere with the execution of policies for groups. To limit who can modify policies for groups and ensure that compliance requirements are being met, when you implement critical security or compliance controls:

- Use custom roles to restrict who can create or modify pipeline execution policies at the project level.
- Configure protected branches for the default branch in your security policy projects to prevent direct pushes.
- Set up merge request approval rules in your security policy projects that require review from designated approvers.
- Monitor and review all policy changes in policies for both groups and projects.

## Policy management

The Policies page displays deployed policies for all available environments. You can check a
policy's information (for example, description or enforcement status), and create and edit deployed
policies:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Secure > Policies.

Policies List Page

A green checkmark in the first column indicates that the policy is enabled and enforced on all groups and projects within its scope. A gray checkmark indicates that the policy is currently not enabled.
