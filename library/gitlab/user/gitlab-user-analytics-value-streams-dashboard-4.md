---
title: "Value stream dashboard: Schedule reports"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream dashboard: Schedule reports."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard.md
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard-3.md
  - by-subject/gitlab/user/gitlab-user-analytics-value-streams-dashboard-5.md
---

# Value stream dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream dashboard: Schedule reports.

## Schedule reports

You can schedule reports using the CI/CD component
[Value Streams Dashboard Scheduled Reports tool](https://gitlab.com/components/vsd-reports-generator).
This tool saves time and effort by eliminating the need to manually search for the right dashboard with the relevant data, so that you can focus on analyzing insights.
By scheduling reports, you can ensure that the decision-makers in your organization receive proactive, timely, and relevant information.

The Scheduled Reports tool collects metrics from projects or groups through the public GitLab GraphQL API,
then builds a report using GitLab Flavored Markdown,
and opens an issue in a specified project.
The issue includes a comparison metrics table in Markdown format.

See an [example scheduled report](https://gitlab.com/components/vsd-reports-generator#example-for-monthly-executive-value-streams-report).
To learn more, see the blog post [New Scheduled Reports Generation tool simplifies value stream management](https://about.gitlab.com/blog/new-scheduled-reports-generation-tool-simplifies-value-stream-management/).

## Customize dashboard panels

You can customize the value stream dashboard and configure what subgroups and projects to include in the page.

To customize the default content of the page, you need to create a YAML configuration file in a project of your choice.
In this file, you can define various settings and parameters, such as title, description, and number of panels.
The file is schema-driven and managed with version control systems like Git.
This enables tracking and maintaining a history of configuration changes, reverting to previous versions if necessary, and collaborating effectively with team members.
Query parameters can still be used to override the YAML configuration.

Before you customize the dashboard panels, you must select a project to store your YAML configuration file.

Prerequisites:

- You must have the Maintainer or Owner role for the group.

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > Analytics.
1. Select the project where you would like to store your YAML configuration file.
1. Select Save changes.

After you have set up the project, set up the configuration file:

1. In the top bar, select Search or go to and find the project you selected in the previous step.
1. In the default branch, create the configuration file: .gitlab/analytics/dashboards/value_streams/value_streams.yaml.
1. In the value_streams.yaml configuration file, fill in the configuration options:

## Customize dashboard panels (cont. 1)

| Field                                      | Description |
|--------------------------------------------|-------------|
| title                                    | Custom name for the panel |
| queryOverrides (formerly data)         | Overrides data query parameters specific to each visualization. |
| namespace (subfield of queryOverrides) | Group or project path to use for the panel |
| filters (subfield of queryOverrides)   | Filters the query for each supported visualization type. |
| visualization                            | The type of visualization to be rendered. Supported options are ai_impact_table, dora_performers_score, namespace_metadata, and usage counts. |
| gridAttributes                           | The size and positioning of the panel |
| xPos (subfield of gridAttributes)      | Horizontal position of the panel |
| yPos (subfield of gridAttributes)      | Vertical position of the panel |
| width (subfield of gridAttributes)     | Width of the panel (max. 12) |
| height (subfield of gridAttributes)    | Height of the panel |
