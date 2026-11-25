---
title: "GitLab Flavored Markdown (GLFM): Escape characters"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Escape characters."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-23.md
  - by-subject/gitlab/user/gitlab-user-markdown-25.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Escape characters.

## Escape characters

Markdown reserves the following ASCII characters to format the page:

```plaintext
! " # $ % & ' ( ) * + , - . / : ; < = > ? @ [ \ ] ^ _ ` { | } ~
```

To use one of these reserved characters in your text, add the backslash character ( \ ) immediately before the
reserved character. When you place the backslash before a reserved character, the Markdown parser omits the
backslash and treats the reserved character as regular text.

Examples:

```plaintext
\# Not a heading

| Food  | Do you like this food? (circle) |
|-------|---------------------------------|
| Pizza | Yes \| No                       |

\**Not bold, just italic text placed between some asterisks*\*
```

When rendered, the example looks similar to:

> \# Not a heading
>
> | Food  | Do you like this food? (circle) |
> |-------|---------------------------------|
> | Pizza | Yes \| No                       |
>
> \**Not bold, just italic text placed between some asterisks*\*

A backslash doesn't always escape the character that follows it. The backslash appears as regular text in the following cases:

- When the backslash appears before a non-reserved character, such as A, 3, or a space.
- When the backslash appears inside of these Markdown elements:
  - Auto-links
  - Inline HTML, such as <kbd>
  - Code blocks
  - Code spans

In these instances you might need to use the equivalent HTML entity, such as &#93; for ].

## Use additional backticks

The previous advice does not apply to code blocks or code spans, where literal contents are always displayed.
Instead, use additional backticks to nest the code.

If you need to include three backticks in a code block, use a greater number of backticks
to create the code block:

`````markdown
To create a code block in Markdown, use three or more matching backticks:

````markdown
```
code
```
````
`````

When rendered, the example looks similar to:

> To create a code block in Markdown, use three or more matching backticks:
>
> ````markdown
> ```
> code
> ```
> ````

To include one or more backticks in a code span, use a greater number of matching backticks
to create the code span. If the content begins and ends with a space, those spaces are also
trimmed:

```markdown
To create a code span in Markdown, use matching backticks: `` `hello, world` ``
```

When rendered, the example looks similar to:

> To create a code span in Markdown, use matching backticks:  hello, world

## Use backslash with backticks

When the backslash ( \ ) character is at the end of an inline code sample, the backslash
can escape the last backtick. In this case, add extra spaces around the inline code,
for example:

```markdown
Use the backslash ` \ ` character to escape inline code that ends in a ` backslash\ `.
```

When rendered, the example looks similar to:

> Use the backslash  \  character to escape inline code that ends in a  backslash\ .

## Footnotes

Footnotes add a link to a note rendered at the end of a Markdown file.

To make a footnote, you need both a reference tag and a separate line (anywhere in the file) with
the note content.

Regardless of the tag names, the relative order of the reference tags determines the rendered
numbering.

Regardless where you put the note, it's always shown at the bottom of the rendered file.

> [!note]
> The rich text editor does not support inserting new footnotes. To insert a new footnote, use the
> plain text editor. For more information, see [issue 365265](https://gitlab.com/gitlab-org/gitlab/-/issues/365265).

For example:

- Referencing footnotes:

  ```markdown
  A footnote reference tag looks like this:[^1]

  This reference tag is a mix of letters and numbers. [^footnote-42]
  ```

- Defining footnotes in a different part of the file:

  ```markdown
  [^1]: This text is inside a footnote.
  [^footnote-42]: This text is another footnote.
  ```

When rendered, footnotes look similar to:

> A footnote reference tag looks like this:[^1]
>
> This reference tag is a mix of letters and numbers.[^footnote-42]
>
> [^1]: This text is inside a footnote.
>
> [^footnote-42]: This text is another footnote.
