---
title: "Policies: Security troubleshooting"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: Security troubleshooting."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-8.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-10.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: Security troubleshooting.

## Security troubleshooting

> [!warning]
> Vulnerability with abuse reports: GitLab Security Policy Bot instances can be banned or deleted through the abuse reporting system, which can prevent scheduled pipelines from running. Administrators should be aware that:
>
> - Reporting a Security Policy Bot for abuse can lead to the bot being banned or deleted.
> - Banning or deleting the bot causes scheduled pipelines to fail.
> - Once banned, you cannot restore the bot through standard administrative actions.
> - Security policy enforcement is completely disrupted until the bot is restored.
>
> To prevent accidental disruption of security policies, administrators should exercise caution when processing abuse reports for internal user accounts.

If you experience issues with Security Policy Bot functionality:

#### Scheduled pipelines not running

If the scheduled pipelines are not running as configured:

- Verify the bot account exists and is not banned or deleted.
- Check that the security policy configuration is valid.
- Ensure the bot has the necessary permissions in the project.

#### Policy jobs failing

If the policy jobs are failing:

- Verify the bot has access to required CI/CD variables.
- Check that referenced CI/CD configuration files exist and are accessible.
- If a job fails with pull access denied and insufficient_scope: authorization failed, check that
  the bot can pull images from another project's container registry.
- Review pipeline logs for specific error messages.

#### Container scanning not triggering

If container scanning is not triggering as configured:

- Confirm container scanning policies are properly configured.
- Verify the bot has registry authentication credentials, if required.
- Check that the latest tag push triggered the expected policy rules.

#### Bot account missing

If the bot account no longer exists:

## Security troubleshooting (cont. 1)

- Re-apply or update the security policy to recreate the bot account.
- Contact your GitLab administrator if the bot was accidentally banned or deleted through abuse reports.

## Troubleshooting

When working with security policies, consider these troubleshooting tips:

- You should not link a security policy project to both a development project and the group or
  subgroup the development project belongs to. Linking this way results in approval
  rules from the merge request approval policies not being applied to merge requests in the development project.
- When creating a merge request approval policy, neither the array severity_levels nor the array
  vulnerability_states in the [scan_finding rule](https://docs.gitlab.com/user/application_security/merge_request_approval_policies.md#scan_finding-rule-type)
  can be left empty. For a working rule, at least one entry must exist for each array.
- The owner of a project can enforce policies for that project, provided they also have permissions to create projects in the group.
  Project owners who are not group members may face limitations in adding or editing policies. If you're unable to manage policies for your project,
  contact your group administrator to ensure you have the necessary permissions in the group.
- For policy conflicts, the most recently applied policy takes precedence.

If you are still experiencing issues, you can [view recent reported bugs](https://gitlab.com/gitlab-org/gitlab/-/issues/?sort=popularity&state=opened&label_name%5B%5D=group%3A%3Asecurity%20policies&label_name%5B%5D=type%3A%3Abug&first_page_size=20) and raise new unreported issues.
