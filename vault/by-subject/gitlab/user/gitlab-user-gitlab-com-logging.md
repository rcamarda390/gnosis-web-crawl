---
title: "Logs on GitLab.com"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/logging
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Logs on GitLab.com."
relates_to: []
---

# Logs on GitLab.com

> Source: https://docs.gitlab.com/user/gitlab_com/logging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Logs on GitLab.com.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

{{< /details >}}

Information about logs on GitLab.com.

## How GitLab.com creates logs

[Fluentd](https://gitlab.com/gitlab-com/runbooks/tree/master/logging/doc#fluentd)
parses GitLab logs, then sends them to:

- [Stackdriver Logging](https://gitlab.com/gitlab-com/runbooks/tree/master/logging/doc#stackdriver),
  which stores logs long-term in Google Cold Storage (GCS).
- [Cloud Pub/Sub](https://gitlab.com/gitlab-com/runbooks/tree/master/logging/doc#cloud-pubsub),
  which forwards logs to an [Elastic cluster](https://gitlab.com/gitlab-com/runbooks/tree/master/logging/doc#elastic)
  using [`pubsubbeat`](https://gitlab.com/gitlab-com/runbooks/tree/master/logging/doc#pubsubbeat-vms).

For more information, see GitLab runbooks for:

- A [detailed list of what gets logged](https://gitlab.com/gitlab-com/runbooks/-/tree/master/docs/logging#what-are-we-logging).
- Current [log retention policies](https://gitlab.com/gitlab-com/runbooks/-/tree/master/docs/logging#retention).
- A [diagram of GitLab logging infrastructure](https://gitlab.com/gitlab-com/runbooks/-/tree/master/docs/logging#logging-infrastructure-overview).

## Erase CI/CD job logs

By default, GitLab does not expire CI/CD job logs. Job logs are retained indefinitely,
and can't be configured on GitLab.com to expire. You can erase job logs by either:

- [Using the Jobs API](../../api/jobs.md#erase-a-job).
- [Deleting the pipeline](../../ci/pipelines/_index.md#delete-a-pipeline) the job belongs to.
