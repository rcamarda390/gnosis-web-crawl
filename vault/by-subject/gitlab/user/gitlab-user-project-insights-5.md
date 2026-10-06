---
title: "Insights: Configure insights"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/insights
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Insights: Configure insights."
relates_to: ["gitlab-user-project-insights", "gitlab-user-project-insights-4"]
---

# Insights

> Source: https://docs.gitlab.com/user/project/insights · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Insights: Configure insights.

## Configure insights

You can configure insights for projects and groups.
After you create a `.gitlab/insights.yml` file in a project, you can also use it for the project's group.

> [!note]
> A custom `.gitlab/insights.yml` file overrides the default configuration.
> To retain the original configuration, copy the content of the [default configuration file](https://gitlab.com/gitlab-org/gitlab/-/blob/master/ee/fixtures/insights/default.yml) as a base.

#### For projects

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the project.

To configure project insights, create a file `.gitlab/insights.yml` either:

- Locally, in the root directory of your project, and push your changes.
- From the UI:
  1. In the top bar, select **Search or go to** and find your project.
  1. Above the file list, select the branch you want to commit to, select the plus icon, then select **New file**.
  1. For the **Filename**, enter `.gitlab/insights.yml`.
  1. In the file editor, enter the configuration.
     See a [configuration example](#example).
  1. Select **Commit changes**.

#### For groups

Prerequisites:

- A project in your group must have a `.gitlab/insights.yml` file.

To configure group insights:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **Analytics**.
1. In the **Insights** section, select a project that contains the `.gitlab/insights.yml` configuration file.
1. Select **Save changes**.
