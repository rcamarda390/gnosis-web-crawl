---
title: "Create users: Create a user through the Rails console"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile/account/create_accounts
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Create users: Create a user through the Rails console."
relates_to: ["gitlab-user-profile-account-create-accounts"]
---

# Create users

> Source: https://docs.gitlab.com/user/profile/account/create_accounts · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Create users: Create a user through the Rails console.

## Create a user through the Rails console

{{< details >}}

- Offering: GitLab Self-Managed

{{< /details >}}

> [!warning]
> Commands that change data can cause damage if not run correctly or under the right conditions.
> Always run commands in a test environment first and have a backup instance ready to restore.

To create a user through the Rails console:

1. Start a [Rails console session](../../../administration/operations/rails_console.md#starting-a-rails-console-session).
1. Run the command according to your GitLab version:

   {{< tabs >}}

   {{< tab title="16.10 and earlier" >}}

   ```ruby
   u = User.new(username: 'test_user', email: 'test@example.com', name: 'Test User', password: 'password', password_confirmation: 'password')
   # u.assign_personal_namespace
   u.skip_confirmation! # Use only if you want the user to be automatically confirmed. If you do not use this, the user receives a confirmation email.
   u.save!
   ```

   {{< /tab >}}

   {{< tab title="16.11 through 17.6" >}}

   ```ruby
   u = User.new(username: 'test_user', email: 'test@example.com', name: 'Test User', password: 'password', password_confirmation: 'password')
   u.assign_personal_namespace(Organizations::Organization.default_organization)
   u.skip_confirmation! # Use only if you want the user to be automatically confirmed. If you do not use this, the user receives a confirmation email.
   u.save!
   ```

   {{< /tab >}}

   {{< tab title="17.7 and later" >}}

   ```ruby
   u = Users::CreateService.new(nil,
     username: 'test_user',
     email: 'test@example.com',
     name: 'Test User',
     password: '123password',
     password_confirmation: '123password',
     organization_id: Organizations::Organization.first.id,
     skip_confirmation: true
   ).execute
   ```

## Create a user through the Rails console (cont. 1)

   > [!note]
   > If you have [disabled new user accounts](../../../administration/settings/sign_up_restrictions.md#disable-new-user-account-creation),
   > you must run this command as an administrator. In the previous command, replace `Users::CreateService.new(nil,`
   > with `Users::CreateService.new(User.find_by(admin: true),`

   {{< /tab >}}

   {{< /tabs >}}
