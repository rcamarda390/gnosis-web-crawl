---
title: "Org mode"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/org_mode
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Org mode."
relates_to:
  - by-subject/gitlab/user/gitlab-user-org-mode-2.md
---

# Org mode

> Source: https://docs.gitlab.com/user/org_mode · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Org mode.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab uses the [gitlab-markup](https://gitlab.com/gitlab-org/gitlab-markup) gem,
which uses the [org-ruby](https://github.com/wallyqs/org-ruby) gem,
to convert Org mode content to HTML.
For a complete reference to Org mode syntax,
see the [Org manual](https://orgmode.org/manuals.html).

You can use Org mode in the following areas:

- Org mode documents (.org) inside repositories
- Snippets, when the snippet file is named with a .org extension
- Wiki pages

## Headings

Leading asterisks (*) render as headings 1 to 6.

```org
* Heading 1
** Heading 2
*** Heading 3
**** Heading 4
***** Heading 5
****** Heading 6
```

#+TITLE: renders as the H1 heading at the top of the page:

```org
#+TITLE: Welcome to Org-mode
```

### Heading anchors

GitLab automatically adds an anchor to every Org mode heading, so you can link to it.

On hover, a link to those anchors becomes visible to make it easier to copy the link to
the heading to use it somewhere else.

The anchors are generated from the content of the heading according to the following rules:

1. All text is converted to lowercase.
1. All characters except letters, numbers, hyphens, and underscores are removed.
1. All spaces are converted to hyphens.
1. If a heading with the same anchor has already been generated,
   a unique incrementing number is appended, starting at 1.

Example:

```org
* This heading has spaces in it
** This heading has an accent in it: Café
** This heading has Unicode in it: 日本語
** This heading has spaces in it
*** This heading has spaces in it
** This heading has 3.5 in it (& parentheses)
** This heading has  multiple spaces and - hyphens_and_underscores
```

Would generate the following heading anchors:

1. #this-heading-has-spaces-in-it
1. #this-heading-has-an-accent-in-it-café
1. #this-heading-has-unicode-in-it-日本語
1. #this-heading-has-spaces-in-it-1
1. #this-heading-has-spaces-in-it-2
1. #this-heading-has-35-in-it--parentheses
1. #this-heading-has--multiple-spaces-and---hyphens_and_underscores

In a snippet, headings also get a prefix derived from the filename,
to prevent anchor collisions across multiple files.
For example, a * TL;DR heading in a file named README.org
gets the anchor #readme-tldr instead of #tldr.

## Lists

Org mode supports unordered lists, ordered lists, description lists, and nested lists.

### Unordered lists

A hyphen (-) or a plus sign (+) creates an unordered list:

```org
- Item one
- Item two
  - Nested item
```

```org
+ Item one
+ Item two
  + Nested item
```

When rendered, both examples look similar to:

> - Item one
> - Item two
>   - Nested item

### Ordered lists

A number followed by a period (.) or a closing parenthesis ()) creates an ordered list:

```org
1. First item
2. Second item
   1. Nested item
```

```org
1) First item
2) Second item
   1) Nested item
```

When rendered, both examples look similar to:

> 1. First item
> 1. Second item
>    1. Nested item

### Description lists

```org
- term1 :: Definition of term one
- term2 :: Definition of term two
```

When rendered, the example looks similar to:

> term1
> : Definition of term one
>
> term2
> : Definition of term two

## Checkboxes

[ ], [X], and [-] after a list marker render as checkbox input elements.
[-] (partially checked) renders as an indeterminate checkbox:

```org
- [-] Prepare release
  - [X] Update changelog
  - [ ] Review merge requests
```

When rendered, the example looks like:

Example of checkboxes in GitLab

Checkboxes also work in ordered lists:

```org
1. [-] Prepare release
   1. [X] Update changelog
   2. [ ] Review merge requests
```

When rendered, the example looks like:

Example of ordered checkboxes in GitLab
