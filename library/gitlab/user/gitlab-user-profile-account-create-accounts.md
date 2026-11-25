---
title: "Create users"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile/account/create_accounts
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Create users."
relates_to:
  - by-subject/gitlab/user/gitlab-user-profile-account-create-accounts-2.md
---

# Create users

> Source: https://docs.gitlab.com/user/profile/account/create_accounts · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Create users.

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

User accounts form the foundation of GitLab collaboration. Every person who needs access to your GitLab
projects requires an account. User accounts control access permissions, track contributions, and maintain
security across your instance.

You can create user accounts in GitLab in different ways:

- Manually create user accounts for teams who value autonomy
- Admin-driven creation for controlled onboarding
- Authentication integration for enterprise environments
- Console access for automation and bulk operations

You can also use the [users API endpoint](https://docs.gitlab.com/api/users.md#create-a-user) to automatically create users.

Choose the right method based on your organization's size, security requirements, and workflows.

## Create a user on the sign-in page

By default, any user visiting your GitLab instance can create an account.
If you have previously [disabled this setting](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#disable-new-user-account-creation), you must turn it back on.

Users can create their own accounts by either:

- Selecting the Register now link on the sign-in page.
- Navigating to your GitLab instance's new user account link (for example: https://gitlab.example.com/users/sign_up).

## Create a user in the Admin area

Prerequisites:

- You must be an administrator for the instance.

To create a user:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Overview > Users.
1. Select New user.
1. In the Account section, enter the required account information.
1. Optional. In the Access section, configure any project limits or user type settings.
1. Select Create user.

GitLab sends an email to the user with a sign-in link, and the user must create a password when
they first sign in. You can also directly [set a password](https://docs.gitlab.com/security/reset_user_password.md#use-the-ui)
for the user.

## Create a user with an authentication integration

GitLab can automatically create user accounts through authentication integrations.
Users are created when they:

- Are provisioned through [SCIM](https://docs.gitlab.com/user/group/saml_sso/scim_setup.md) in the identity provider.
- Sign in for the first time with:
  - [LDAP](https://docs.gitlab.com/administration/auth/ldap/_index.md)
  - [Group SAML](https://docs.gitlab.com/user/group/saml_sso/_index.md)
  - An [OmniAuth provider](https://docs.gitlab.com/integration/omniauth.md) that has the setting allow_single_sign_on turned on
