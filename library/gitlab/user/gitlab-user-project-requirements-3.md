---
title: "Requirements management: Imported CSV file format"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/requirements
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Requirements management: Imported CSV file format."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-requirements.md
  - by-subject/gitlab/user/gitlab-user-project-requirements-2.md
---

# Requirements management

> Source: https://docs.gitlab.com/user/project/requirements · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Requirements management: Imported CSV file format.

## Imported CSV file format

When importing requirements from a CSV file, it must be formatted in a certain way:

- Header row: CSV files must include the following headers:
  title and description. The headers are case-insensitive.
- Columns: data from columns other than title and description is not imported.
- Separators: the column separator is automatically detected from the header row.
  Supported separator characters are: commas (,), semicolons (;), and tabs (\t).
  The row separator can be either CRLF or LF.
- Double-quote character: the double-quote (") character is used to quote fields,
  enabling the use of the column separator in a field (see the third line in the
  sample CSV data below). To insert a double-quote (") in a quoted
  field, use two double-quote characters in succession ("").
- Data rows: below the header row, succeeding rows must follow the same column
  order. The title text is required, while the description is optional and can be left empty.

Sample CSV data:

```plaintext
title,description
My Requirement Title,My Requirement Description
Another Title,"A description, with a comma"
"One More Title","One More Description"
```

## File size

The limit depends on the configuration value of Max Attachment Size for the GitLab instance.

For GitLab.com, it is set to 10 MB.

## Export requirements to a CSV file

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

You can export GitLab requirements to a
[CSV file](https://en.wikipedia.org/wiki/Comma-separated_values) sent to your default notification
email as an attachment.

By exporting requirements, you and your team can import them into another tool or share them with
your customers. Exporting requirements can aid collaboration with higher-level systems, as well as
audit and regulatory compliance tasks.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role.

To export requirements:

1. In a project, go to >.
1. In the upper-right corner, select the vertical ellipsis ,
   then select .

   A confirmation dialog appears.

1. Under, select which fields to export.

   All fields are selected by default. To exclude a field from being exported, clear the checkbox next to it.

1. Select. The exported CSV file is sent to the email address associated with your user.

### Exported CSV file format

You can preview the exported CSV file in a spreadsheet editor, such as Microsoft Excel,
OpenOffice Calc, or Google Sheets.

The exported CSV file contains the following headers:

- Requirement ID
- Title
- Description
- Author
- Author Username
- Created At (UTC)
- State
- State Updated At (UTC)
