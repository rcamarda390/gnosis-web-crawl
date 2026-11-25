---
title: "GitLab.com rate limits: Service Desk email rate limit"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Service Desk email rate limit."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-6.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-8.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Service Desk email rate limit.

## Service Desk email rate limit

GitLab.com limits by plan the number of outbound Service Desk notification emails
a top-level group can send each hour and each day:

| Plan                                   | Hourly limit | Daily limit |
| -------------------------------------- | ------------ | ----------- |
| Free, Premium trial, Ultimate trial    | 100          | 700         |
| Open Source                            | 1,500        | 10,000      |
| Premium                                | 5,000        | 50,000      |
| Ultimate, Ultimate trial paid customer | Unlimited    | Unlimited   |

For details, see
[Service Desk email rate limit](https://docs.gitlab.com/administration/instance_limits.md#service-desk-email-rate-limit).

### Limits for new paid top-level groups

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/265987) in GitLab 19.6 [with a flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named service_desk_paid_namespace_probation. Enabled on GitLab.com.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

When a top-level group moves to a paid plan, the Free plan limits apply to its Service Desk emails for seven days.
After seven days, the limits for the group's plan apply.
These reduced limits also apply to groups on the Ultimate and Ultimate trial paid customer plans,
which otherwise have no limit.

The seven days start when the group moves to a paid plan, including from a Premium trial or Ultimate trial:

- Renewing a subscription does not restart the seven days.
- If a group moves back to the Free plan and later to a paid plan again, the seven days start again.

Groups on the Open Source, Premium trial, or Ultimate trial plans keep the limits for their plan.

To request an exception for a top-level group, contact [GitLab Support](https://support.gitlab.com).

## Service Desk external participant limit

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268802) in GitLab 19.7 [with a flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named service_desk_external_participant_limit. Disabled by default.

> [!flag]
> The availability of this limit is controlled by a feature flag.
> For more information, see the history.

GitLab.com limits by plan the number of new [external participants](https://docs.gitlab.com/user/project/service_desk/external_participants.md)
a top-level group can add each day:

| Plan                                   | Daily limit |
| -------------------------------------- | ----------- |
| Free, Premium trial, Ultimate trial    | 20          |
| Premium, Open Source                   | 50          |
| Ultimate, Ultimate trial paid customer | 150         |

The limit applies to email addresses added with:

- The [/add_email quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).
- The [/convert_to_ticket quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).
- The Cc header of an email to Service Desk, if you
  [add external participants from the Cc header](https://docs.gitlab.com/user/project/service_desk/external_participants.md#add-external-participants-from-the-cc-header).

All projects and subgroups in the top-level group share the limit.
The sender of the email that creates a Service Desk ticket does not count against the limit.

Each day lasts 24 hours from when the top-level group adds its first new external participant.
Each email address counts only one time each day, even if you add it to more than one ticket.

When the top-level group reaches the limit:

- GitLab does not add new email addresses with the /add_email quick action,
  and shows an error message.
- GitLab does not convert an issue to a ticket with the /convert_to_ticket quick action,
  and shows an error message.
- GitLab does not add new email addresses from the Cc header, and adds an internal note to the ticket.
- GitLab still adds email addresses already counted that day.
