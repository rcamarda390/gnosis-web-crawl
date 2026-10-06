---
title: "Requirements management: Export requirements to a CSV file"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/requirements
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Requirements management: Export requirements to a CSV file."
relates_to: ["gitlab-user-project-requirements", "gitlab-user-project-requirements-3"]
---

# Requirements management

> Source: https://docs.gitlab.com/user/project/requirements · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Requirements management: Export requirements to a CSV file.

## Export requirements to a CSV file

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

You can export GitLab requirements to a
[CSV file](https://en.wikipedia.org/wiki/Comma-separated_values) sent to your default notification
email as an attachment.

By exporting requirements, you and your team can import them into another tool or share them with
your customers. Exporting requirements can aid collaboration with higher-level systems, as well as
audit and regulatory compliance tasks.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role.

To export requirements:

1. In a project, go to **Plan** > **Requirements**.
1. In the upper-right corner, select the vertical ellipsis ({{< icon name="ellipsis_v" >}}),
   then select **Export as CSV** ({{< icon name="export" >}}).

   A confirmation dialog appears.

1. Under **Advanced export options**, select which fields to export.

   All fields are selected by default. To exclude a field from being exported, clear the checkbox next to it.

1. Select **Export requirements**. The exported CSV file is sent to the email address associated with your user.

### Exported CSV file format

<!-- vale gitlab_base.Spelling = NO -->

You can preview the exported CSV file in a spreadsheet editor, such as Microsoft Excel,
OpenOffice Calc, or Google Sheets.

<!-- vale gitlab_base.Spelling = YES -->

The exported CSV file contains the following headers:

- Requirement ID
- Title
- Description
- Author
- Author Username
- Created At (UTC)
- State
- State Updated At (UTC)
