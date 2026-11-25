---
title: "User account: Set your status"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use User account: Set your status."
relates_to:
  - by-subject/gitlab/user/gitlab-user-profile.md
  - by-subject/gitlab/user/gitlab-user-profile-3.md
  - by-subject/gitlab/user/gitlab-user-profile-5.md
---

# User account

> Source: https://docs.gitlab.com/user/profile · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User account: Set your status.

## Set your status

Set your status to let others know your availability. Others can see your status when they hover over your avatar, name, or username. Your status is publicly visible even if you've made your user profile page private.

Your status consists of the following elements. You can use each separately to indicate your status.

- An emoji to indicate your status.
- A message that describes your availability. You can include emoji codes like :palm_tree: or :bulb:. Maximum of 100 characters.
- A checkbox that adds a Busy badge to your status.

To set your current status:

1. In the upper-right corner, select your avatar.
1. Select Set status. If you've previously set a status, select Edit status instead.
1. Optional. Enter a status message.
1. Optional. Select the Set yourself as busy checkbox.
1. Optional. Select a value from the Clear status after dropdown list.
1. Select Set status.

Your status is updated. You can also set your status from the user settings page or with the [Users API](https://docs.gitlab.com/api/users.md#set-your-user-status).

## Set your time zone

You can set your local time zone to:

- Display your local time on your profile, and in places where hovering over your name shows information about you.
- Align your contribution calendar with your local time to better reflect when your contributions were made

To set your time zone:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the Time settings section, select your time zone from the dropdown list.

## Change the email displayed on your commits

A commit email is an email address displayed in every Git-related action carried out through the GitLab interface.

Any of your own verified email addresses can be used as the commit email.
Your primary email is used by default.
If your commit email is no longer verified, commits made in the GitLab UI use your primary email instead.

To change your commit email:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the Commit email dropdown list, select an email address.
1. Select Update profile settings.

## Change your primary email

Your primary email is the default email address for your login, commit email, and notification email.
If your primary email changes, your original primary email is added as a secondary email. This feature
allows commits made with your original primary email to remain associated with your account.

To change your primary email:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the Email field, enter your new email address.
1. Select Update profile settings.
1. Optional. Select the confirmation email if you have not previously added this email to your GitLab.com account.

## Set your public email

You can select one of your configured email addresses to be displayed on your public profile:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the Public email field, select one of the available email addresses.
1. Select Update profile settings.

### Use an automatically-generated private commit email

GitLab provides an automatically-generated private commit email address,
so you can keep your email information private.

To use a private commit email:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the Commit email dropdown list, select Use a private email.
1. Select Update profile settings.

Every Git-related action uses the private commit email.

To stay fully anonymous, you can also copy the private commit email
and configure it on your local machine by using the following command:

```shell
git config --global user.email <your email address>
```
