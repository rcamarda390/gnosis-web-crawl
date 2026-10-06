---
title: "Value stream analytics: Feature availability (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Value stream analytics: Feature availability (cont. 1)."
relates_to: ["gitlab-user-group-value-stream-analytics", "gitlab-user-group-value-stream-analytics-9", "gitlab-user-group-value-stream-analytics-11"]
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Value stream analytics: Feature availability (cont. 1).

## Feature availability (cont. 1)

| Feature                                              | Group (Premium, Ultimate)                                                                        | Project (Premium, Ultimate)        | Project (Free) |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------------------------|----------------------|
| Create custom value streams                          | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}} Only one value stream (default) is present with the default stages |
| Create custom stages                                 | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}}                   |
| Filtering (for example, by author, label, milestone) | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< yes >}}                  |
| Stage time chart                                     | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}}                   |
| Total time chart                                     | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}}                   |
| Task by type chart                                   | {{< yes >}}                                                                                           | {{< no >}}                              | {{< no >}}                   |

## Feature availability (cont. 2)

| Feature                                              | Group (Premium, Ultimate)                                                                        | Project (Premium, Ultimate)        | Project (Free) |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------------------------|----------------------|
| DORA Metrics                                         | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}}                   |
| Cycle time and lead time summary (Lifecycle metrics) | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}}                   |
| New issues, commits, and deploys (Lifecycle metrics) | {{< yes >}} Excluding commits                                                                        | {{< yes >}}                             | {{< yes >}}                  |
| Uses aggregated backend                              | {{< yes >}}                                                                                           | {{< yes >}}                             | {{< no >}}                   |
| Date filter behavior                                 | Filters items [finished in the date range](https://gitlab.com/groups/gitlab-org/-/work_items/6046) | Filters items by creation date. | Filters items by creation date. |
| Authorization                                        | At least reporter                                                                             | At least reporter               | Can be public        |
