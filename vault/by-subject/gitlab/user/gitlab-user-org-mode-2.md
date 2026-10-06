---
title: "Org mode: Checkboxes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/org_mode
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Org mode: Checkboxes."
relates_to: ["gitlab-user-org-mode", "gitlab-user-org-mode-3"]
---

# Org mode

> Source: https://docs.gitlab.com/user/org_mode · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Org mode: Checkboxes.

## Checkboxes

`[ ]`, `[X]`, and `[-]` after a list marker render as checkbox input elements.
`[-]` (partially checked) renders as an indeterminate checkbox:

<!--
Translation note: DO NOT TRANSLATE this example.
The example must stay untranslated to stay in sync with the image.
-->

```org
- [-] Prepare release
  - [X] Update changelog
  - [ ] Review merge requests
```

When rendered, the example looks like:

![Example of checkboxes in GitLab](img/org_mode_checkboxes_v19_2.png)

Checkboxes also work in ordered lists:

<!--
Translation note: DO NOT TRANSLATE this example.
The example must stay untranslated to stay in sync with the image.
-->

```org
1. [-] Prepare release
   1. [X] Update changelog
   2. [ ] Review merge requests
```

When rendered, the example looks like:

![Example of ordered checkboxes in GitLab](img/org_mode_checkboxes_ordered_v19_2.png)

## Tables

Pipes (`|`) create a table.
A separator row made of dashes (`-`) and plus signs (`+`) turns the row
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
> - This line shows a [link to a file in the same directory](permissions.md)
> - This line shows a [relative link to a file one directory higher](../_index.md)
> - This line links to a [heading on the same page, using a `#` and the heading anchor](#headings)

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
| `*bold*`                        | **bold**                              |
| `/italic/`                      | *italic*                              |
| `+strikethrough+`               | ~~strikethrough~~                     |
| `=verbatim=`                    | `verbatim`                            |
| `~code~`                        | `code`                                |
| `This is a ^{superscript} text` | This is a <sup>superscript</sup> text |
| `This is a _{subscript} text`   | This is a <sub>subscript</sub> text   |

## Images

Linking to an image file without description text embeds the image inline:

```org
[[img/markdown_logo_v17_11.png]]
```

When rendered, the example looks similar to:

![GitLab logo](img/markdown_logo_v17_11.png)

## Horizontal rules

Five or more consecutive hyphens (`-`) create a horizontal rule:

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
