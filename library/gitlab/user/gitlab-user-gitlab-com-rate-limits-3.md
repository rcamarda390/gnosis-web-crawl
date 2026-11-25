---
title: "GitLab.com rate limits: Advanced Capacity"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits: Advanced Capacity."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-2.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-4.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits: Advanced Capacity.

## Advanced Capacity

- Tier: Premium, Ultimate
- Offering: GitLab.com

> [!disclaimer]
> This page contains information related to upcoming products, features, and functionality. It is important to note that the information presented is for informational purposes only. Please do not rely on this information for purchasing or planning purposes. The development, release, and timing of any products, features, or functionality may be subject to change or delay and remain at the sole discretion of GitLab Inc.

Advanced Capacity raises the rate limits for a top-level group.

The Advanced Capacity Pack is a flat annual add-on for a group with a sustained need above
its plan's limits. This add-on has no usage charges.

Overage covers occasional spikes above your limit.
On each day your group exceeds its plan or Advanced Capacity Pack limit, you pay a fixed daily price.
Your group cannot exceed the overage band you select when you buy or renew. For the bands, see
[GitLab pricing](https://about.gitlab.com/pricing/).
Overage is on by default when you buy or renew a subscription. An Owner of the top-level group can
turn off overage at any time, which keeps the group at its plan or Advanced Capacity Pack limit.

The Enterprise Capacity Pack covers sustained needs above the Advanced Capacity Pack.
For more information, contact your account team or [GitLab sales](https://about.gitlab.com/sales/).

If your usage is already above a new plan limit, requests above that limit are not rate-limited
through your current subscription term. The new Premium and Ultimate limits are planned to take
effect in January 2027, and GitLab does not enforce them until Advanced Capacity is available to buy.
For more information, see [GitLab pricing](https://about.gitlab.com/pricing/).

## Current rate limits

These limits are in effect on GitLab.com today, and they continue to apply after
rate limits by plan are introduced.

GitLab checks your plan's limits first, then the limits in this table. Whichever limit is lower
applies. A limit in this table can be lower than your plan's limit, so you might reach it first.

For example, authenticated API traffic for a user is limited to 2,000 requests each minute. On
Free and Premium, the burst limit for your plan is lower, so you reach that first. On Ultimate,
the burst limit is also 2,000 requests each minute, so the two limits are the same.
