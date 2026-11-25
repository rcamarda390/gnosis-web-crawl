---
title: "Policies: Understanding match_mode"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: Understanding match_mode."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-2.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-4.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: Understanding match_mode.

## Understanding match_mode

When you specify multiple scope conditions (for example, both projects and groups), the match_mode
field determines how these conditions are combined:

- all (default): The policy applies only to projects that match all of the specified conditions.
  This mode is more restrictive and maintains backward compatibility with existing policies.
- any: The policy applies to projects that match any of the specified conditions.
  This mode is more permissive and useful when you want to target different sets of projects with a single policy.

For example, if you specify both a list of including projects and a list of including groups:

- With match_mode: all, a project must be in the projects list and belong to one of the specified groups.
- With match_mode: any, a project is in scope if it's in the projects list or belongs to one of the specified groups.

When you combine excluding and including conditions with match_mode: any, be aware that
the excluding condition broadens the policy's reach. Because OR logic means the policy applies
if any condition matches, an excluding groups condition (which matches all projects
except those in the excluded groups) means the policy applies to most projects,
regardless of what is specified in including conditions.

For example, a policy that excludes group-2 from the groups list and includes specific projects group-1/project-1-1 and group-2/project-2-1:

 ```yaml
policy_scope:
  match_mode: any
  groups:
    excluding:
      - id: 200  # group-2
  projects:
    including:
      - id: 101  # group-1/project-1-1
      - id: 201  # group-2/project-2-1
```

With this configuration, the policy applies not only to the two explicitly included projects, but
also to all other projects outside group-2 (such as group-1/project-1-2, which is not
listed in the including projects). The excluding groups condition matches any
project not in group-2, and with OR logic, a single match is sufficient for the policy to
apply.

## Scope examples

In this example, the scan execution policy enforces a SAST scan in every release pipeline, on
every project with the compliance frameworks with an ID either 2 or 11 applied to them.

```yaml
---
scan_execution_policy:
- name: Enforce specified scans in every release pipeline
  description: This policy enforces a SAST scan for release branches
  enabled: true
  rules:
  - type: pipeline
    branches:
    - release/*
  actions:
  - scan: sast
  policy_scope:
    compliance_frameworks:
      - id: 2
      - id: 11
```

In this example, the scan execution policy enforces a secret detection and SAST scan on pipelines
for the default branch, on all projects in the group with ID 203 (including all descendent
subgroups and their projects), excluding the project with ID 64.

```yaml
- name: Enforce specified scans in every default branch pipeline
  description: This policy enforces secret detection and SAST scans for the default branch
  enabled: true
  rules:
  - type: pipeline
    branches:
    - main
  actions:
  - scan: secret_detection
  - scan: sast
  policy_scope:
    groups:
      including:
        - id: 203
    projects:
      excluding:
        - id: 64
```

In this example, the scan execution policy enforces a SAST scan on all projects except archived
projects. This is useful when you have many archived projects that should not be scanned.

```yaml
- name: Enforce SAST scan excluding archived projects
  description: This policy enforces SAST scans but excludes archived projects
  enabled: true
  rules:
  - type: pipeline
    branches:
    - main
  actions:
  - scan: sast
  policy_scope:
    projects:
      excluding:
        - type: archived
```

In this example, the scan execution policy uses match_mode: any to enforce a secret detection
scan on either specific high-priority projects or on all projects within specific groups. Without
match_mode: any, a project must be in the projects list and in one of the specified
groups for the policy to apply.
