---
title: "GitLab Duo and SDLC trends: Code generation volume trends"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo and SDLC trends: Code generation volume trends."
relates_to: ["gitlab-user-analytics-duo-and-sdlc-trends", "gitlab-user-analytics-duo-and-sdlc-trends-3", "gitlab-user-analytics-duo-and-sdlc-trends-5"]
---

# GitLab Duo and SDLC trends

> Source: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo and SDLC trends: Code generation volume trends.

## Code generation volume trends

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/573972) in GitLab 18.5.

{{< /history >}}

The **Code generation volume trends** chart displays the volume of code generated through Code Suggestions over the last 180 days, aggregated by month. The chart shows:

- **Lines of code accepted**: Lines of code from Code Suggestions that were accepted.
- **Lines of code shown**: Lines of code displayed in Code Suggestions.

## GitLab Duo Code Review requests by role

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/574003) in GitLab 18.7.

{{< /history >}}

The **GitLab Duo Code Review requests by role** chart displays the number of Code Review requests over the last 180 days, aggregated by month. The chart shows:

- **Review requests by authors**: Number of Code Review requests made by the merge request author. This includes code reviews requested automatically through the project setting and manually in the merge request by the author.
- **Review requests by non-authors**: Number of Code Review requests made by users other than the merge request author. For example, reviewers who ask GitLab Duo to review the merge request changes.

Higher author adoption indicates teams embracing automated review workflows.

## GitLab Duo Code Review comments sentiment

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/574005) in GitLab 18.8.

{{< /history >}}

The **GitLab Duo Code Review comments sentiment** chart displays the sentiment of Code Review comments over the last 180 days, measured by positive (👍) and negative (👎) reaction rates. The chart shows:

- **Approval rate**: The percentage of Code Review comments that received positive (👍) reactions.
- **Disapproval rate**: The percentage of Code Review comments that received negative (👎) reactions.

When interpreting your analytics, keep in mind that:

- Negativity bias is expected. Users tend to flag problems, but rarely acknowledge good suggestions, even when applying them.
- Low reaction rates are common. Focus on whether code improves and reviews complete faster.
- Rising disapproval (👎) rates signal issues. Stable or declining disapproval rates indicate healthy adoption of GitLab Duo Code Review.

## Returning GitLab Duo users by feature

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/576752) in GitLab 19.2.

{{< /history >}}

The **Returning GitLab Duo users by feature** chart displays the retention rate over the last 180 days for each GitLab Duo feature: Code Suggestions, GitLab Duo Chat, Root cause analysis, and GitLab Duo Code Review.

Hover over a point to view for the selected feature and period:

- **Retention rate**: Percentage of users from the previous period who use the feature again in the selected period.
  Calculated as the number of returning users in the selected period divided by the number of users in the previous period.

The chart starts from the second period in the selected date range.
The first period doesn't show a retention rate because there is no earlier period to compare against.

## GitLab Duo metrics by user

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/574420) in GitLab 18.7.

{{< /history >}}

The user metrics tables display usage of different GitLab Duo features by individual users over the last 30 days.

- **GitLab Duo Code Suggestions usage by user**: Number of code suggestions accepted, and the code suggestions acceptance rate.
- **GitLab Duo Code Review usage by user**: Number of code reviews requested as the merge request author from GitLab Duo, and number of reactions (:thumbsup: and :thumbsdown:) to code review comments.
- **GitLab Duo Root Cause Analysis usage by user**: Number of troubleshooting requests from GitLab Duo.
- **GitLab Duo usage by user**: Number of GitLab Duo events made by the user.
- **Flows usage by user**: Number of times a user triggers a specific flow.
