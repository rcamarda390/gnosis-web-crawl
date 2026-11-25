---
title: "GitLab Query Language (GLQL): Advanced Search integration"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/glql
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Query Language (GLQL): Advanced Search integration."
relates_to:
  - by-subject/gitlab/user/gitlab-user-glql.md
  - by-subject/gitlab/user/gitlab-user-glql-5.md
---

# GitLab Query Language (GLQL)

> Source: https://docs.gitlab.com/user/glql · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Query Language (GLQL): Advanced Search integration.

## Advanced Search integration

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/210854) in GitLab 18.6 as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) with [feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named glql_work_items and glql_es_integration. Enabled by default.
- Feature flag glql_work_items removed in GitLab 18.10.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

GLQL uses Advanced Search when available to speed up queries. Advanced Search
provides faster response times for complex queries across large datasets.

Advanced Search is:

- Enabled by default for GitLab.com and GitLab Dedicated paid subscriptions.
- Available for GitLab Self-Managed when an administrator
  [enables Advanced Search](https://docs.gitlab.com/integration/advanced_search/elasticsearch.md#enable-advanced-search).

If Advanced Search isn't available, GLQL uses PostgreSQL instead.
