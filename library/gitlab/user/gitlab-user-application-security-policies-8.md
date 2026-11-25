---
title: "Policies: Pull images from another project's container registry"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/policies
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Policies: Pull images from another project's container registry."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-policies.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-7.md
  - by-subject/gitlab/user/gitlab-user-application-security-policies-9.md
---

# Policies

> Source: https://docs.gitlab.com/user/application_security/policies · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Policies: Pull images from another project's container registry.

## Pull images from another project's container registry

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/257932) in GitLab 19.4.2.

Jobs that the Security Policy Bot runs can use images from another project's container registry,
for example a central project for scanner images. The Security Policy Bot is not a member
of that project. The bot is an external user, so the project's internal visibility
does not give it access either.

The bot can pull images from a private or internal project when:

- The project that runs the policy job, or one of its parent groups, is on the
  [CI/CD job token allowlist](https://docs.gitlab.com/ci/jobs/ci_job_token.md#add-a-group-or-project-to-the-job-token-allowlist).
- The project that hosts the images has its job token allowlist enabled. It must not
  [allow access from any project](https://docs.gitlab.com/ci/jobs/ci_job_token.md#allow-any-project-to-access-your-project).
- The project that hosts the images has its
  [container registry visibility](https://docs.gitlab.com/packages/container_registry/_index.md#change-visibility-of-the-container-registry)
  set to.

If the project is public and its container registry visibility is set to,
the bot can pull images regardless of the job token allowlist settings.

## Limitations and restrictions

Be aware of the following limitations for the GitLab Security Policy Bot:

- Cannot be manually deleted: You cannot delete the bot in the UI.
- Cannot be modified: You cannot manually change the user settings or permissions.
- Project-bound: Each bot instance is tied to a specific project and you cannot shared an instance across projects.
- Policy-dependent: The bot's functionality is entirely dependent on the security policies configured for the project.

## Remove bot after subscription change

The Security Policy Bot is removed automatically when it is no longer needed:

- When the associated project is deleted, a background worker removes the orphaned bot.
- When your license or subscription expires or is downgraded to a tier that does not
  support security policies, a scheduled worker unassigns the security policy project
  and removes the bot from affected projects.

Namespaces that were downgraded before this automated cleanup was introduced might
still have the bot as a project member. A leftover bot:

- Is not a billable user and does not count toward seat limits.
- Runs pipelines and enforces policies only when the namespace has an eligible
  subscription and active security policies.
- Is created again only if the namespace has both an eligible subscription and
  active security policies.

A cleanup for these leftover bots is proposed in
[issue 619403](https://gitlab.com/gitlab-org/gitlab/-/work_items/619403).
You cannot remove the bot in the UI, even as an administrator. To remove a
leftover bot, contact [GitLab Support](https://about.gitlab.com/support/).
