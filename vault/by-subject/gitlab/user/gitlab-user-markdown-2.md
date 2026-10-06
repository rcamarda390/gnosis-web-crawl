---
title: "GitLab Flavored Markdown (GLFM): Markdown and accessibility"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Flavored Markdown (GLFM): Markdown and accessibility."
relates_to: ["gitlab-user-markdown", "gitlab-user-markdown-3"]
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Flavored Markdown (GLFM): Markdown and accessibility.

## Markdown and accessibility

When you use GitLab Flavored Markdown, you are creating digital content.
This content should be as accessible as possible to your audience.
The following list is not exhaustive, but it provides guidance for some of the GitLab Flavored Markdown styles to pay
particular attention to:

### Accessible headings

Use heading formatting to create a logical heading structure.
The structure of headings on a page should make sense, like a good table of contents.
Ensure that there is only one `h1` element on a page, that heading levels are not skipped, and that they are nested correctly.

### Accessible tables

To keep tables accessible and scannable, tables should not have any empty cells.
If there is no otherwise meaningful value for a cell, consider entering "N/A" or "None".

### Accessible images and videos

Describe the image or video in the `[alt text]`. Make the description accurate, succinct, and unique.
Don't use `image of` or `video of` in the description. For more information, see [WebAim Alternative Text](https://webaim.org/techniques/alttext/).

## Work item and merge request titles

{{< history >}}

- Full GitLab Flavored Markdown support [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/184070) in GitLab 18.0.
- Full GitLab Flavored Markdown support [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/224839) in GitLab 18.11.

{{< /history >}}

Titles of issues, merge requests, epics, and other work items do not support full GitLab Flavored Markdown.
Titles support only:

- Code spans (`` `code` ``), without support for [using additional backticks](#use-additional-backticks) or escaping.
- Emoji (`:emoji:` shortcodes and custom emoji).
- Auto-linked URLs.
- [GitLab-specific references](#gitlab-specific-references) like `#123`,
  `@user`, and `!456`.

Standard Markdown syntax like bold, italic, links, headings, lists, and other block-level formatting is not processed in titles.
For example, the title `` **Merge request title** `` is not displayed in bold and is displayed with the asterisks.

## Headings

Create headings from 1 to 6 by using `#`.

```markdown
# H1
## H2
### H3
#### H4
##### H5
###### H6
```

Alternatively, for H1 and H2, use an underline style:

```markdown
Alt-H1
======

Alt-H2
------
```

## Heading anchors

{{< history >}}

- Heading link generation [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/440733) in GitLab 17.0.

{{< /history >}}

GitLab automatically adds an anchor to every Markdown heading,
so you can link to it.

On hover, a link to those anchors becomes visible to make it easier to copy the link to
the heading to use it somewhere else.

The anchors are generated from the content of the heading according to the following rules:

1. All text is converted to lowercase.
1. All characters except letters, numbers, hyphens, and underscores are removed.
1. All spaces are converted to hyphens.
1. If a heading with the same anchor has already been generated,
   a unique incrementing number is appended, starting at 1.

Example:

<!--
Translation note: DO NOT TRANSLATE this example. The example must stay untranslated
to stay in sync with the example anchors.
-->

```markdown
# This heading has spaces in it
## This heading has a :thumbsup: in it
# This heading has Unicode in it: 한글
## This heading has spaces in it
### This heading has spaces in it
## This heading has 3.5 in it (and parentheses)
## This heading has  multiple spaces and --- hyphens_and_underscores
```

Would generate the following heading anchors:

1. `#this-heading-has-spaces-in-it`
1. `#this-heading-has-a-thumbsup-in-it`
1. `#this-heading-has-unicode-in-it-한글`
1. `#this-heading-has-spaces-in-it-1`
1. `#this-heading-has-spaces-in-it-2`
1. `#this-heading-has-35-in-it-and-parentheses`
1. `#this-heading-has--multiple-spaces-and-----hyphens_and_underscores`

In a snippet, headings also get a prefix derived from the filename,
to prevent anchor collisions across multiple files.
For example, a `## TL;DR` heading in a file named `README.md`
gets the anchor `#readme-tldr` instead of `#tldr`.
