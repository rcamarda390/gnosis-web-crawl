---
title: "Org mode: Tables"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/org_mode
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Org mode: Tables."
relates_to:
  - by-subject/gitlab/user/gitlab-user-org-mode.md
  - by-subject/gitlab/user/gitlab-user-org-mode-3.md
---

# Org mode

> Source: https://docs.gitlab.com/user/org_mode · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Org mode: Tables.

## Tables

Pipes (|) create a table.
A separator row made of dashes (-) and plus signs (+) turns the row
above it into the table header:

```org
| Item  | Unit price ($) | Quantity | Subtotal ($) |
|-------+----------------+----------+--------------|
| Eggs  |              3 |        2 |            6 |
| Milk  |              2 |        1 |            2 |
| Bread |              1 |        3 |            3 |
|-------+----------------+----------+--------------|
| Total |                |          |           11 |
#+TBLFM: $>=$2*$3::@>$>=vsum(@I..@II)
```

When rendered, the example looks similar to:

> | Item  | Unit price ($) | Quantity | Subtotal ($) |
> |-------|----------------|----------|--------------|
> | Eggs  | 3              | 2        | 6            |
> | Milk  | 2              | 1        | 2            |
> | Bread | 1              | 3        | 3            |
> | Total |                |          | 11           |

## Links

You can create links in multiple ways:

```org
- This line shows an [[https://example.com][inline-style link]]
- This line shows a [[./permissions.md][link to a file in the same directory]]
- This line shows a [[../_index.md][relative link to a file one directory higher]]
- This line links to a [[#headings][heading on the same page, using a `#` and the heading anchor]]
```

When rendered, the example looks similar to:

> - This line shows an [inline-style link](https://example.com)
> - This line shows a [link to a file in the same directory](https://docs.gitlab.com/user/permissions.md)
> - This line shows a [relative link to a file one directory higher](by-subject/gitlab/general/gitlab-user.md)
> - This line links to a heading on the same page, using a # and the heading anchor

### URL auto-linking

Almost any URL you put into your text is auto-linked:

```org
See https://example.com for details.
```

When rendered, the example looks similar to:

> See <https://example.com> for details.

## Emphasis

| Style                           | Output                                |
|---------------------------------|---------------------------------------|
| *bold*                        | bold                              |
| /italic/                      | *italic*                              |
| +strikethrough+               | ~~strikethrough~~                     |
| =verbatim=                    | verbatim                            |
| ~code~                        | code                                |
| This is a ^{superscript} text | This is a <sup>superscript</sup> text |
| This is a _{subscript} text   | This is a <sub>subscript</sub> text   |

## Images

Linking to an image file without description text embeds the image inline:

```org
[[img/markdown_logo_v17_11.png]]
```

When rendered, the example looks similar to:

GitLab logo

## Horizontal rules

Five or more consecutive hyphens (-) create a horizontal rule:

```org
Paragraph before.

-----

Paragraph after.
```

When rendered, the example looks similar to:

> Paragraph before.
>
> ---
>
> Paragraph after.

## Comments

Lines that start with # followed by a space aren't rendered:

```org
Visible before.

# This line is a comment and isn't rendered.

Visible after.
```

When rendered, the example looks similar to:

> Visible before.
>
> Visible after.

Content between #+BEGIN_COMMENT and #+END_COMMENT isn't rendered:

```org
Visible before the block.

#+BEGIN_COMMENT
This entire block is a comment.
None of these lines are rendered.
#+END_COMMENT

Visible after the block.
```

When rendered, the example looks similar to:

> Visible before the block.
>
> Visible after the block.

A heading marked with COMMENT right after the heading markers,
and everything nested under it, isn't rendered:

```org
* Visible heading

Some visible text.

* COMMENT Hidden heading

This text isn't rendered.

** Nested under hidden heading

This text isn't rendered either.

* Another visible heading
```

Only Visible heading and Another visible heading, and the text between them,
appear in the rendered output.
