---
title: "GitLab Duo and SDLC trends: GitLab Duo usage metrics (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo and SDLC trends: GitLab Duo usage metrics (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-duo-and-sdlc-trends.md
  - by-subject/gitlab/user/gitlab-user-analytics-duo-and-sdlc-trends-2.md
  - by-subject/gitlab/user/gitlab-user-analytics-duo-and-sdlc-trends-4.md
---

# GitLab Duo and SDLC trends

> Source: https://docs.gitlab.com/user/analytics/duo_and_sdlc_trends · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo and SDLC trends: GitLab Duo usage metrics (cont. 1).

## GitLab Duo usage metrics (cont. 1)

- Feature usage: Number of users who used at least one GitLab Duo or GitLab Duo Agent Platform feature.
- Agent Platform chats: Number of chat sessions initiated through GitLab Duo Agent Platform.
- Agent Platform flows: Number of agent flows (excluding chats) executed through GitLab Duo Agent Platform.
- Non-Agentic Chat usage: Number of users who used Non-Agentic Chat.
- Root Cause Analysis usage: Number of users who used Root Cause Analysis.
- Code Review requests: Number of Code Review requests made on merge requests.
  This includes requests initiated by both merge request authors and non-authors.
- Code Review comments: Number of Code Review comments posted on merge request diffs.
- Code Suggestions usage: Number of users who used Code Suggestions.
  On GitLab.com, data updates every five minutes.
  GitLab counts Code Suggestions usage only if the user has pushed code to the project in the current month.
- Code Suggestions acceptance rate: Percentage of code suggestions provided by GitLab Duo that have been accepted by code contributors.

## Development metrics

- [Lead time](by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md)
- [Median time to merge](by-subject/gitlab/user/gitlab-user-analytics-merge-request-analytics.md)
- [Deployment frequency](by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md)
- [Merge request throughput](by-subject/gitlab/user/gitlab-user-analytics-merge-request-analytics.md)
- [Critical vulnerabilities over time](https://docs.gitlab.com/user/application_security/vulnerability_report/_index.md)
- [Contributor count](https://docs.gitlab.com/user/profile/contributions_calendar.md#user-contribution-events)

## Pipeline metrics

The Pipeline metrics table displays metrics for the pipelines run in the selected project.

- Total pipeline runs: Number of pipeline runs in the project.
- Median duration: Median duration (in minutes) of a pipeline run.
- Success rate: Percentage of pipeline runs that completed successfully.
- Failure rate: Percentage of pipeline runs that completed with failures.

## Pipelines using GitLab Duo Agent Platform

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/587303) in GitLab 19.0.

The Pipelines using GitLab Duo Agent Platform chart displays the number of pipelines run over the last 180 days, aggregated by month. The chart shows:

- With Agent Platform: Number of pipelines triggered by GitLab Duo Agent Platform.
- All pipelines: Total number of pipelines run in the namespace.

## GitLab Duo Code Suggestions acceptance by language

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/454809) in GitLab 18.5.

The GitLab Duo Code Suggestions acceptance by language chart displays the number of Code Suggestions accepted by programming language for the last 30 days.

Hover over a bar to view for each language:

- Suggestions accepted: Number of suggestions accepted by users.
- Suggestions shown: Number of suggestions shown to users.
- Acceptance rate: Percentage of suggestions accepted.
  Calculated as the number of accepted code suggestions divided by the total number of code suggestions shown.

## GitLab Duo Code Suggestions acceptance by IDE

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/550064) in GitLab 18.7.
- Chart tooltip [changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/636194) to show only suggestions accepted in GitLab 19.7.

The GitLab Duo Code Suggestions acceptance by IDE chart displays the number of Code Suggestions accepted by IDE for the last 30 days.

Hover over a bar to view the number of suggestions accepted for that IDE.

## Code generation volume trends

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/573972) in GitLab 18.5.

The Code generation volume trends chart displays the volume of code generated through Code Suggestions over the last 180 days, aggregated by month. The chart shows:

- Lines of code accepted: Lines of code from Code Suggestions that were accepted.
- Lines of code shown: Lines of code displayed in Code Suggestions.
