---
title: "GitLab Flavored Markdown (GLFM): Lists (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Lists (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-4.md
  - by-subject/gitlab/user/gitlab-user-markdown-6.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Lists (cont. 1).

## Lists (cont. 1)

```markdown
1. First ordered list item

  (Misaligned paragraph of first item.)

1. Another item
```

When rendered, the example looks similar to:

> 1. First ordered list item
>
>   (Misaligned paragraph of first item.)
>
> 1. Another item

Ordered lists that are the first sub-item of an unordered list item must have a preceding blank line if they don't start with 1..

For example, with a blank line:

```markdown
- Unordered list item

  5. First ordered list item
```

When rendered, the example looks similar to:

> - Unordered list item
>
>   5. First ordered list item

If the blank line is missing, the second list item renders as part of the first one:

```markdown
- Unordered list item
  5. First ordered list item
```

When rendered, the example looks similar to:

> - Unordered list item
>   5. First ordered list item

CommonMark ignores blank lines between ordered and unordered list items, and considers them part of a single list. The items are rendered as a
[loose](https://spec.commonmark.org/0.30/#loose) list. Each list item is enclosed in a paragraph tag and therefore has paragraph spacing and margins.
This makes the list look like there is extra spacing between each item.

For example:

```markdown
- First list item
- Second list item

- A different list
```

When rendered, the example looks similar to:

> - First list item
> - Second list item
>
> - A different list

CommonMark ignores the blank line and renders this as one list with paragraph spacing.

## Description lists

- Description lists [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/26314) in GitLab 17.7.
- Term anchors [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/606644) in GitLab 19.7.

A description list is a list of terms with corresponding descriptions.
Each term can have multiple descriptions.
In HTML this is represented with <dl>, <dt>, and <dd> tags.

GitLab adds an anchor to each term, so you can link to it.
Term anchors follow the same rules as heading anchors and share their numbering.
For example, if a term and a later heading are both Setup, the term anchor is #setup
and the heading anchor is #setup-1.
Unlike headings, terms don't show a link on hover.

To create a description list, place the term on one line, with the description on the next line beginning with a colon.

```markdown
Fruits
: apple
: orange

Vegetables
: broccoli
: kale
: spinach
```

You can also have a blank line between the term and description.

```markdown
Fruits

: apple

: orange
```

> [!note]
> The rich text editor does not support inserting new description lists. To insert a new description list, use the
> plain text editor. For more information, see [issue 535956](https://gitlab.com/gitlab-org/gitlab/-/issues/535956).

## Task lists

You can add task lists anywhere Markdown is supported.

- In issues, merge requests, epics, and comments, you can select the boxes.
- In all other places, you cannot select the boxes. You must edit the Markdown manually
  by adding or removing an x in the brackets.

Besides complete and incomplete, tasks can also be inapplicable. Selecting an inapplicable checkbox
in an issue, merge request, epic, or comment has no effect.

To create a task list, follow the format of an ordered or unordered list:

```markdown
- [x] Completed task
- [~] Inapplicable task
- [ ] Incomplete task
  - [x] Sub-task 1
  - [~] Sub-task 2
  - [ ] Sub-task 3

1. [x] Completed task
1. [~] Inapplicable task
1. [ ] Incomplete task
   1. [x] Sub-task 1
   1. [~] Sub-task 2
   1. [ ] Sub-task 3
```

Task list as rendered by GitLab

You can also add task lists to table cells.

To mark a task complete, use x or X in the brackets.
To mark a task inapplicable, use ~.
Put a space after the closing bracket, or the item renders as plain text.
