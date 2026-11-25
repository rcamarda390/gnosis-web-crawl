---
title: "GitLab Flavored Markdown (GLFM): Task lists in tables"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Task lists in tables."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-11.md
  - by-subject/gitlab/user/gitlab-user-markdown-13.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Task lists in tables.

## Task lists in tables

- Native Markdown syntax for task items in table cells [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/219037) in GitLab 18.9.

You can add a task item checkbox in a Markdown table cell.
The checkbox must be the only content in the cell:

```markdown
| Complete | Task                    |
| -------- | ----------------------- |
|   [x]    | Refactor the backend    |
|   [ ]    | Refactor the frontend   |
|   [~]    | Inapplicable task       |
```

When rendered, the example looks similar to:

Rendered task list in a Markdown table.

To add multiple task items in a single cell, or task items with additional text,
use an HTML table with Markdown in the cells:

```html
<table>
<thead>
<tr><th>header 1</th><th>header 2</th></tr>
</thead>
<tbody>
<tr>
<td>cell 1</td>
<td>cell 2</td>
</tr>
<tr>
<td>cell 3</td>
<td>

- [ ] Task one
- [ ] Task two

</td>
</tr>
</tbody>
</table>
```

You can also [create a table in the rich text editor](https://docs.gitlab.com/user/rich_text_editor.md#tables) and insert a task list then.

## Copy and paste from a spreadsheet

If you're working in spreadsheet software (for example, Microsoft Excel, Google
Sheets, or Apple Numbers), GitLab creates a Markdown table when you copy and paste
from a spreadsheet. For example, suppose you have the
following spreadsheet:

Copy from spreadsheet

Select the cells and copy them to your clipboard. Open a GitLab Markdown
entry and paste the spreadsheet:

Paste to Markdown table

## Sort tables

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/239559) as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 19.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named markdown_sortable_table_columns. Disabled by default.
- [Generally available](https://gitlab.com/groups/gitlab-org/-/work_items/23004) in GitLab 19.5. Feature flag markdown_sortable_table_columns removed.

In a rendered table, you can sort the rows by the values in a column.

To sort a table:

1. In a column header, select .
1. Select .
1. Select to restore the original row order.

You can also select anywhere in the column header cell, including text and empty space,
to perform the same sort actions.
Links in headers open without sorting the table.

The button's icon and tooltip show the next action.
To view the tooltip, hover over the button or move keyboard focus to it.
To sort with a keyboard, move focus to the column header or its sort button and press
<kbd>Enter</kbd> or <kbd>Space</kbd>.

Sorting behavior:

- Values sort alphabetically and are case-insensitive.
- Numbers and dates sort as text, not by their numeric or chronological value.
- Empty cells always sort to the bottom of the table, in both ascending and descending order.

You can sort by only one column at a time.
When you sort by a different column, the previous sort clears.

Exclusions:

- Tables with fewer than two rows of data or more than 1,000 rows.
- Tables with no header row or more than one header row.
- Tables with cells that span multiple rows or columns.
- Tables with more than one <tbody> section.
- Tables inside another table.
- JSON tables.
- Tables in the [rich text editor](https://docs.gitlab.com/user/rich_text_editor.md).
