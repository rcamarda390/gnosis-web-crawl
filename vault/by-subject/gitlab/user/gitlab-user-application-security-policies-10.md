---
title: "Policies: Resynchronize policies with the GraphQL API"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Policies: Resynchronize policies with the GraphQL API."
relates_to: ["gitlab-user-application-security-policies", "gitlab-user-application-security-policies-9"]
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Policies: Resynchronize policies with the GraphQL API.

## Resynchronize policies with the GraphQL API

If you notice inconsistencies in any of the policies, such as policies that aren't being enforced or approvals that are incorrect, you can manually force a resynchronization of the policies with the GraphQL `resyncSecurityPolicies` mutation:

```graphql
mutation {
  resyncSecurityPolicies(input: { fullPath: "group-or-project-path" }) {
    errors
  }
}
```

Set `fullPath` to the path of the project or group to which the security policy project is assigned.

#### Resynchronize projects with the GraphQL API

If the affected project inherits the policy from a group or subgroup, you can resynchronize only that project:

```graphql
mutation {
  resyncSecurityPolicies(
    input: {
      fullPath: "project-path"
      relationship: INHERITED
    }
  ) {
    errors
  }
}
```

Set `fullPath` to the path of the project that inherits the policy. Use `relationship: INHERITED` to resynchronize policies inherited by that project without resynchronizing the entire group or subgroup.
