---
title: "Policies: policy_scope keyword (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: policy_scope keyword (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-3.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: policy_scope keyword (cont. 1).

## policy_scope keyword (cont. 1)

| Field                   | Type     | Possible values          | Description |
|-------------------------|----------|--------------------------|-------------|
| match_mode | string | all, any | [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/569793) in GitLab 18.10. Determines how the policy handles multiple scope conditions. Use all (default) to require that all conditions match, or any to require that at least one condition matches. |
| compliance_frameworks | array  | Not applicable           | List of IDs of the compliance frameworks in scope for enforcement, in an array of objects with key id. |
| projects              | object | including, excluding | Use excluding: or including: then list the IDs of the projects you wish to include or exclude, in an array of objects with key id. You can also exclude projects by type using type: personal for personal projects or type: archived for archived projects. |
| groups                | object | including, excluding | Use excluding: or including: then list the IDs of the groups you wish to include or exclude, in an array of objects with key id. Only groups linked to the same security policy project can be listed in the policy. |
| business_impact | object | including, excluding | [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/228920) in GitLab 18.11 with a flag named security_attributes_policy_scope. Enabled by default. Feature flag [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241805) in GitLab 19.5. List the IDs of the Business Impact [security attribute](https://docs.gitlab.com/user/attributes/_index.md) values to include or exclude, in an array of objects with key id. |

## policy_scope keyword (cont. 2)

| Field                   | Type     | Possible values          | Description |
|-------------------------|----------|--------------------------|-------------|
| application | object | including, excluding | [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/229939) in GitLab 19.0 with a flag named security_attributes_policy_scope. Enabled by default. Feature flag [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241805) in GitLab 19.5. List the IDs of the Application [security attribute](https://docs.gitlab.com/user/attributes/_index.md) values to include or exclude, in an array of objects with key id. |
| business_unit | object | including, excluding | [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/232179) in GitLab 19.0 with a flag named security_attributes_policy_scope. Enabled by default. Feature flag [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241805) in GitLab 19.5. List the IDs of the Business Unit [security attribute](https://docs.gitlab.com/user/attributes/_index.md) values to include or exclude, in an array of objects with key id. |
| exposure | object | including, excluding | [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/234105) in GitLab 19.0 with a flag named security_attributes_policy_scope. Enabled by default. Feature flag [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/241805) in GitLab 19.5. List the IDs of the Exposure [security attribute](https://docs.gitlab.com/user/attributes/_index.md) values to include or exclude, in an array of objects with key id. |

## Empty collections in policy_scope

When a policy_scope field is set to an empty collection ([]), it is treated as if the field
were omitted entirely. This means the policy applies to all projects without any restrictions.

Specifically:

- projects: { including: [] } applies the policy to all projects, not to zero projects.
- groups: { including: [] } applies the policy to all groups, not to zero groups.
- compliance_frameworks: [] applies the policy to all projects, not to projects with no framework.

This behavior maintains backward compatibility with existing policies that rely on having empty collections being treated as if the filter was not provided.

To prevent a policy from applying to any project, set enabled: false instead of
using an empty collection:

```yaml
policy_scope:
  projects:
    including:
      - id: 123
enabled: false  # Disables the policy entirely
```
