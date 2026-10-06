---
title: "Policies: Empty collections in `policy_scope`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Policies: Empty collections in `policy_scope`."
relates_to: ["gitlab-user-application-security-policies", "gitlab-user-application-security-policies-2", "gitlab-user-application-security-policies-4"]
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Policies: Empty collections in `policy_scope`.

## Empty collections in `policy_scope`

When a `policy_scope` field is set to an empty collection (`[]`), it is treated as if the field
were omitted entirely. This means the policy applies to all projects without any restrictions.

Specifically:

- `projects: { including: [] }` applies the policy to all projects, not to zero projects.
- `groups: { including: [] }` applies the policy to all groups, not to zero groups.
- `compliance_frameworks: []` applies the policy to all projects, not to projects with no framework.

This behavior maintains backward compatibility with existing policies that rely on having empty collections being treated as if the filter was not provided.

To prevent a policy from applying to any project, set `enabled: false` instead of
using an empty collection:

```yaml
policy_scope:
  projects:
    including:
      - id: 123
enabled: false  # Disables the policy entirely
```

## Understanding `match_mode`

When you specify multiple scope conditions (for example, both `projects` and `groups`), the `match_mode`
field determines how these conditions are combined:

- **`all` (default)**: The policy applies only to projects that match all of the specified conditions.
  This mode is more restrictive and maintains backward compatibility with existing policies.
- **`any`**: The policy applies to projects that match any of the specified conditions.
  This mode is more permissive and useful when you want to target different sets of projects with a single policy.

For example, if you specify both a list of including projects and a list of including groups:

- With `match_mode: all`, a project must be in the projects list **and** belong to one of the specified groups.
- With `match_mode: any`, a project is in scope if it's in the projects list **or** belongs to one of the specified groups.

When you combine `excluding` and `including` conditions with `match_mode: any`, be aware that
the `excluding` condition broadens the policy's reach. Because OR logic means the policy applies
if any condition matches, an excluding groups condition (which matches all projects
except those in the excluded groups) means the policy applies to most projects,
regardless of what is specified in `including` conditions.

For example, a policy that excludes `group-2` from the groups list and includes specific projects `group-1/project-1-1` and `group-2/project-2-1`:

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

## Understanding `match_mode` (cont. 1)

With this configuration, the policy applies not only to the two explicitly included projects, but
also to all other projects outside `group-2` (such as `group-1/project-1-2`, which is not
listed in the including projects). The excluding groups condition matches any
project not in `group-2`, and with OR logic, a single match is sufficient for the policy to
apply.
