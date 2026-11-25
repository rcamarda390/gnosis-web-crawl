---
title: "Policies: Annotate IDs in policy.yml"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: Annotate IDs in policy.yml."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-6.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-8.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: Annotate IDs in policy.yml.

## Annotate IDs in policy.yml

Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/497774) as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md) in GitLab 18.1 with an annotate_ids option defined in the policy.yml file.

To simplify your policy.yml file, GitLab can automatically add comments after IDs, such as project IDs, group IDs, user IDs, or compliance framework IDs. The annotations help users identify the meaning or origin of each ID, which makes the policy.yml file easier to understand and maintain.

To enable this experimental feature, add an annotate_ids section to the experiments section in the .gitlab/security-policies/policy.yml file for your security policy project:

```yaml
experiments:
  annotate_ids:
    enabled: true
```

After you enable the option, any change to the security policies made with the GitLab policy editor creates annotation comments next to the IDs in the policy.yml file.

> [!note]
> To apply the annotations, you must use the policy editor. If you edit the policy.yml file manually (for example, with a Git commit), the annotations are not applied.

For example:

```yaml
# Example policy.yml with annotated IDs
approval_policy:
- name: Your policy name
  # ... other policy fields ...
  policy_scope:
    projects:
      including:
      - id: 361 # my-group/my-project
  actions:
  - type: require_approval
    approvals_required: 1
    user_approvers_ids:
    - 75 # jane.doe
    group_approvers_ids:
    - 203 # security-approvers
```

> [!note]
> When you apply annotations for the first time, GitLab creates the annotations for all IDs in the policy.yml file, including those in policies that you aren't editing.

## GitLab Security Policy Bot user

GitLab Security Policy Bot is an internal user that executes security policies across your GitLab instance. This bot is essential for security policies and scheduled pipelines to function properly.

The Security Policy Bot is responsible for:

- Scheduled pipeline execution: Triggers pipelines defined in scan execution policies with type: schedule rules.
- Container scanning automation: Triggers container scanning jobs when images are pushed with the latest tag.
- Policy enforcement: Executes security scans and compliance checks as defined in your security policies.
- Pipeline creation: Creates and manages policy-driven pipelines in projects where security policies are enforced.

## Account characteristics

The Security Policy Bot has the following characteristics:

- Created automatically in every project where a security policy is enforced.
- Runs with Guest role permissions in projects, with specific additional permissions.
- Does not count toward license limits as it is marked as an internal user.
- Is an [external user](https://docs.gitlab.com/administration/external_users.md), so it can access internal projects only where it is a member.
- Each project gets its own Security Policy Bot instance when policies are applied.

## Permissions and access

The Security Policy Bot operates with minimal but essential permissions:

- Repository access: Read-only access to the repository content required for policy execution.
- Pipeline creation: Ability to create and trigger pipelines for policy enforcement.
- CI/CD variables: Access to project and group variables according to the variable precedence rules.
- Registry access: Can pull images from the container registry of its own project. To pull images
  from another project's container registry, see
  pull images from another project's container registry.
