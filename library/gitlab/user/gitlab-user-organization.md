---
title: "Organizations"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/organization
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Organizations."
relates_to:
  - by-subject/gitlab/user/gitlab-user-organization-2.md
---

# Organizations

> Source: https://docs.gitlab.com/user/organization · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed
- Status: Beta

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/409913) in GitLab 16.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ui_for_organizations. Disabled by default.

> [!flag]
> The availability of this feature is controlled by feature flags.

An organization is the top-level entity in the GitLab hierarchy. Each organization
contains one or more [top-level groups](by-subject/gitlab/user/gitlab-user-namespace.md),
and all of their subgroups and projects.

An organization acts as an administration layer above those groups,
with a dedicated Organization Admin area where you can administer organization
settings and manage users.

For more information about the state of organization development,
see [epic 9265](https://gitlab.com/groups/gitlab-org/-/epics/9265).

Organizations are in closed beta, and available by invitation only to a limited set of
beta participants.

## Create an organization

Create an organization from an existing top-level group.

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/247436) in GitLab 19.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named org_stage_beta. Disabled by default.

Prerequisites:

- The Owner role for the top-level group you start from,
  and for any other top-level group you want to include.

To create an organization from an existing top-level group:

1. In the top bar, select Search or go to and find your group. This group must be at the top level.
1. In the left sidebar, select Settings > General.
1. Expand Advanced.
1. In the Create an organization section, select Create organization.
1. Optional. To change the default name of your organization, select Edit organization name and enter a name. You can change the name as needed in the next step.
1. Optional. If you have the Owner role for multiple top-level groups, in the
   Assign top-level groups confirmation dialog, drag those groups into the organization container.
   Groups you do not assign are not included.
1. Select Continue.
1. In the Confirm your organization confirmation dialog, review the proposed structure.
1. Select Confirm.

After you confirm your organization structure:

- Your groups and projects transfer into the organization asynchronously.
- Users who are members of a transferred group or project become organization members.
- You receive an email when the transfer is ready. Larger groups take longer to transfer.
- Any user with the Owner role in all of the transferred top-level groups becomes an organization administrator.
- Links to [security policy projects](https://docs.gitlab.com/application_security/policies/enforcement/security_policy_projects.md#link-to-a-security-policy-project)
  that cross the boundary of a transferred top-level group are removed.

You can change the organization name, URL, description, visibility, and avatar later from the Organization Admin area.

## Create an organization (cont. 1)

> [!note]
> After you confirm your organization structure, you cannot add or remove top-level groups yourself. If you want to add additional top-level groups to your organization after confirmation, contact support for help.
> You also cannot delete the organization while it holds groups or projects.
> If you must make changes, [contact support](https://support.gitlab.com/).

## Go to your organization

If you are a member of one or more organizations, you can go to any of them from the
Organizations page. To access an organization:

1. In the left sidebar, select Organizations.
1. From the list, select the organization you want to go to.
