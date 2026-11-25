---
title: "Time tracking: Available time units"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/time_tracking
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Time tracking: Available time units."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-time-tracking.md
  - by-subject/gitlab/user/gitlab-user-project-time-tracking-3.md
---

# Time tracking

> Source: https://docs.gitlab.com/user/project/time_tracking · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Time tracking: Available time units.

## Available time units

The following time units are available:

| Time unit | What to type                | Conversion rate |
| --------- | --------------------------- | --------------- |
| Month     | mo, month, or months  | 4 w (160 h)     |
| Week      | w, week, or weeks     | 5 d (40 h)      |
| Day       | d, day, or days       | 8 h             |
| Hour      | h, hour, or hours     | 60 m            |
| Minute    | m, minute, or minutes |                 |

### Limit displayed units to hours

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed, GitLab Dedicated

GitLab administrators can limit the display of time units to hours.
To do so:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select Settings > Preferences.
1. Expand Localization.
1. Under Time tracking, select the Limit display of time tracking units to hours checkbox.
1. Select Save changes.

With this option turned on, 75h is displayed instead of 1w 4d 3h.

## Related topics

- Time tracking GraphQL references:
  - [Connection](https://docs.gitlab.com/api/graphql/reference/objects.md#timelogconnection)
  - [Fields](https://docs.gitlab.com/api/graphql/reference/objects.md#timelog)
  - [Timelogs](https://docs.gitlab.com/api/graphql/reference/queries.md#timelogs)
  - [Group timelogs](https://docs.gitlab.com/api/graphql/reference/objects.md#group)
  - [Project Timelogs](https://docs.gitlab.com/api/graphql/reference/objects.md#project)
  - [User Timelogs](https://docs.gitlab.com/api/graphql/reference/interfaces.md#user)
