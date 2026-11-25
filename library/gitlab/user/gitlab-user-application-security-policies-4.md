---
title: "Policies: Scope examples (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: Scope examples (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-3.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-5.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: Scope examples (cont. 1).

## Scope examples (cont. 1)

```yaml
- name: Enforce secret detection on priority projects or security groups
  description: This policy enforces secret detection on specific projects or all projects in security-focused groups
  enabled: true
  rules:
  - type: pipeline
    branches:
    - main
  actions:
  - scan: secret_detection
  policy_scope:
    match_mode: any
    projects:
      including:
        - id: 123  # High-priority project outside of security groups
        - id: 456  # Another critical project
    groups:
      including:
        - id: 78   # Security team's group
        - id: 90   # Compliance team's group
```

In this example, the scan execution policy enforces a SAST scan on the default branch, on every
project that has the Business Impact security attribute value with ID 5 (for example,
Mission Critical). Projects gain or lose this scope as the attribute is added or removed, with no
change to the policy.

```yaml
- name: Enforce SAST on mission-critical projects
  description: This policy enforces a SAST scan on projects with a Business Impact security attribute
  enabled: true
  rules:
  - type: pipeline
    branches:
    - main
  actions:
  - scan: sast
  policy_scope:
    business_impact:
      including:
        - id: 5
```

## Separation of duties

Separation of duties is vital to successfully implementing policies. Implement policies that achieve
the necessary compliance and security requirements, while allowing development teams to achieve
their goals.

Security and compliance teams:

- Should be responsible for defining policies and working with development teams to ensure the
  policies meet their needs.

Development teams:

- Should not be able to disable, modify, or circumvent the policies in any way.

To enforce a security policy project on a group, subgroup, or project, you must have either:

- The Owner role in that group, subgroup, or project.
- A custom role in that group, subgroup, or project with the manage_security_policy_link permission.

The Owner role and custom roles with the manage_security_policy_link permission follow the standard hierarchy rules across groups, subgroups, and projects:

| Organization unit | Group owner or group manage_security_policy_link permission | Subgroup owner or subgroup manage_security_policy_link permission | Project owner or project manage_security_policy_link permission |
|-------------------|---------------------------------------------------------------|---------------------------------------------------------------------|-------------------------------------------------------------------|
| Group | Yes | No | No |
| Subgroup | Yes | Yes | No |
| Project | Yes | Yes | Yes |

## Required permissions

To create and manage security policies:

- For policies enforced on groups: You must have the Maintainer or Owner role for the group.
- For policies enforced on projects:
  - You must be the project owner.
  - You must be a group member with permissions to create projects in the group.

> [!note]
> If you're not a group member, you may face limitations in adding or editing policies for your project. The ability to create and manage policies requires permissions to create projects in the group. Make sure you have the required permissions in the group, even when working with project-level policies.

## Policy recommendations

When implementing policies, consider the following recommendations.

## Branch names

When specifying branch names in a policy, use a generic category of protected branches, such as
default branch or all protected branches, not individual branch names.

A policy is enforced on a project only if the specified branch exists in that project. For example,
if your policy enforces rules on branch main, but some projects in scope are using production as
their default branch, the policy is not applied for the latter.
