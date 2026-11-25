---
title: "Control GitLab Duo Agent Platform availability: Turn GitLab Duo Core on or off"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/turn_on_off
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Control GitLab Duo Agent Platform availability: Turn GitLab Duo Core on or off."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off-2.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off-4.md
---

# Control GitLab Duo Agent Platform availability

> Source: https://docs.gitlab.com/user/duo_agent_platform/turn_on_off · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Control GitLab Duo Agent Platform availability: Turn GitLab Duo Core on or off.

## Turn GitLab Duo Core on or off

GitLab Duo Core is included with Premium and Ultimate subscriptions.

- If you are an existing customer from GitLab 17.11 or earlier, you must turn on features for GitLab Duo Core.
- If you are a new customer in GitLab 18.0 or later, GitLab Duo Core is automatically turned on and no further action is needed.

If you were an existing customer with a Premium or Ultimate subscription before May 15, 2025,
when you upgrade to GitLab 18.0 or later, to use GitLab Duo Core, you must turn it on.

### On GitLab.com

- Tier: [Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier), Premium, Ultimate

- Available on the Free tier on GitLab.com with GitLab Credits in GitLab 18.10.

Prerequisites:

- The Owner role for the top-level group.

To change GitLab Duo Core availability for a top-level group:

1. In the top bar, select Search or go to and find your top-level group.
1. Select Settings > GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo availability, select an option.
1. Under GitLab Duo Core, select or clear the Turn on features for GitLab Duo Core checkbox.
   If you selected Always off for GitLab Duo availability, you cannot access
   this setting.
1. Select Save changes.

It might take up to 10 minutes for the change to take effect.

### On GitLab Self-Managed

Prerequisites:

- Administrator access.
- An instance with one of the following:
  - An active GitLab Duo Pro, Enterprise, or Self-Hosted add-on with a paid license.
  - Active GitLab Credits.

To change GitLab Duo Core availability for an instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo availability, select an option.
1. Under GitLab Duo Core, select or clear the Turn on features for GitLab Duo Core checkbox.
   If you selected Always off for GitLab Duo availability, you cannot access
   this setting.
1. Select Save changes.

## Turn on beta and experimental features

GitLab Duo features that are experimental and beta are turned off by default.
These features are subject to the [Testing Agreement](https://handbook.gitlab.com/handbook/legal/testing-agreement/).

## On GitLab.com

- Tier: [Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier), Premium, Ultimate

- Available on the Free tier on GitLab.com with GitLab Credits in GitLab 18.10.

Prerequisites:

- The Owner role for the top-level group.

To turn on GitLab Duo experiment and beta features for a top-level group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Select Change configuration.
1. Under Feature preview, select Turn on experiment and beta GitLab Duo features.
1. Select Save changes.

This setting [cascades to all projects](https://docs.gitlab.com/user/project/merge_requests/approvals/settings.md#cascade-settings-from-the-instance-or-top-level-group)
that belong to the group.
