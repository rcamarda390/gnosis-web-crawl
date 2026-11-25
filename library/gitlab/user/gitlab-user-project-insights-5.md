---
title: "Insights: Parameters (cont. 5)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/insights
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Insights: Parameters (cont. 5)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-insights.md
  - by-subject/gitlab/user/gitlab-user-project-insights-4.md
---

# Insights

> Source: https://docs.gitlab.com/user/project/insights · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Insights: Parameters (cont. 5).

## Parameters (cont. 5)

- Limit of 100 projects [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/267465) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named insights_query_limits. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Use projects.only to specify the projects from which issuables
are queried.
You can specify up to 100 projects.
If you specify more, the chart displays an error.

Projects listed in this parameter are ignored when:

- They don't exist.
- The current user doesn't have sufficient permissions to read them.
- They are outside the group.

Example:

```yaml
monthlyBugsCreated:
  title: "Monthly bugs created"
  description: "Open bugs created per month"
  type: bar
  query:
    data_source: issuables
    params:
      issuable_type: issue
      issuable_state: opened
      filter_labels:
        - bug
  projects:
    only:
      - 3                         # You can use the project ID
      - groupA/projectA           # Or full project path
      - groupA/subgroupB/projectC # Projects in subgroups can be included
      - groupB/project            # Projects outside the group will be ignored
```

## Configure insights

You can configure insights for projects and groups.
After you create a .gitlab/insights.yml file in a project, you can also use it for the project's group.

> [!note]
> A custom .gitlab/insights.yml file overrides the default configuration.
> To retain the original configuration, copy the content of the [default configuration file](https://gitlab.com/gitlab-org/gitlab/-/blob/master/ee/fixtures/insights/default.yml) as a base.

#### For projects

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the project.

To configure project insights, create a file .gitlab/insights.yml either:

- Locally, in the root directory of your project, and push your changes.
- From the UI:
  1. In the top bar, select Search or go to and find your project.
  1. Above the file list, select the branch you want to commit to, select the plus icon, then select New file.
  1. For the Filename, enter .gitlab/insights.yml.
  1. In the file editor, enter the configuration.
     See a configuration example.
  1. Select Commit changes.

#### For groups

Prerequisites:

- A project in your group must have a .gitlab/insights.yml file.

To configure group insights:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > Analytics.
1. In the Insights section, select a project that contains the .gitlab/insights.yml configuration file.
1. Select Save changes.
