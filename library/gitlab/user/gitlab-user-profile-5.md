---
title: "User account: Follow users"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/profile
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use User account: Follow users."
relates_to:
  - by-subject/gitlab/user/gitlab-user-profile.md
  - by-subject/gitlab/user/gitlab-user-profile-4.md
  - by-subject/gitlab/user/gitlab-user-profile-6.md
---

# User account

> Source: https://docs.gitlab.com/user/profile · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User account: Follow users.

## Follow users

You can follow or unfollow users from either:

- Their user profiles.
- The small popover that appears when you hover over a user's name.

The maximum number of users you can follow is 300.

Blocked users don't appear in the followers list on user profiles.

### Disable following and being followed by other users

You can disable following and being followed by other users.

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. Select Preferences.
1. Clear the Enable follow users checkbox.
1. Select Save changes.

> [!note]
> When this feature is being disabled, all current followed/following connections are deleted.

## View a user's activity

GitLab tracks [user contribution activity](https://docs.gitlab.com/user/contributions_calendar.md).
To view a user's activity:

1. Go to the user's profile.
1. In the GitLab menu, select Activity.

A list of Most Recent Activity contributions is displayed.

## View your activity

To view your activity:

1. In the top bar, select Search or go to.
1. Select Your work.
1. Select Activity.
1. Optional. To filter your activity by contribution type, in the Your Activity tab, select a tab:

   - All: All contributions you made in your groups and projects.
   - Push events: Push events you made in your projects.
   - Merge events: Merge requests you accepted in your projects.
   - Issue events: Issues you opened and closed in your projects.
   - Comments: Comments you posted in your projects.
   - Wiki: Wiki pages you created and updated in your projects.
   - Designs: Designs you added, updated, and removed in your projects.
   - Team: Projects you joined and left.
1. Optional. To subscribe to an RSS feed of this activity, in the upper-right corner,
   select the feed symbol .

The feed always contains all activity from projects you are a member of, regardless
of the tab or filter you selected. The feed URL contains a
[feed token](https://docs.gitlab.com/security/tokens/_index.md#feed-token) that authenticates you.

## Sign-in services

Instead of using a regular username and password to sign in to GitLab, you can use a sign-in service instead.

### Connect a sign-in service

To connect a sign-in service to use for signing in to GitLab:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the left sidebar, select Access > Password and authentication.
1. Locate the Service sign-in section.
1. Under the Connected Accounts section, select the button that corresponds with the service you want to sign in
   with.
1. Follow the instructions for the selected service to start signing in with it.

### Disconnect a sign-in service

To disconnect a sign-in service used for signing in to GitLab:

1. In the upper-right corner, select your avatar.
1. Select Edit profile.
1. In the left sidebar, select Access > Password and authentication.
1. Locate the Service sign-in section.
1. Under the Connected Accounts section, select Disconnect next to the button that corresponds with the service
   you no longer want to sign in with.

## Stay signed in for one week

By default, you are signed out of GitLab after seven days (10080 minutes) of inactivity or until you close your browser
window, whichever comes first.

GitLab administrators can
[change this default](https://docs.gitlab.com/administration/settings/account_and_limit_settings.md#customize-the-default-session-duration).

On GitLab Self-Managed and GitLab Dedicated, you might be prompted to sign in again after your
session expires. For more information, see
[session duration](https://docs.gitlab.com/administration/settings/account_and_limit_settings.md#session-duration).

## Stay signed in indefinitely

To remain signed in indefinitely, select the Remember me checkbox on the GitLab sign-in page.

You remain signed in because, although the server sets a session time of one week, your browser stores a secure token
that enables automatic reauthentication.

GitLab administrators can [turn off the Remember me setting](https://docs.gitlab.com/administration/settings/account_and_limit_settings.md#session-duration) for environments
that require sessions to expire periodically for security or compliance purposes.
