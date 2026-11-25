---
title: "GitLab Flavored Markdown (GLFM): Alerts"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Alerts."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-19.md
  - by-subject/gitlab/user/gitlab-user-markdown-21.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Alerts.

## Alerts

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/24482) in GitLab 17.10.

Alerts can be used to highlight or call attention to something. The alert syntax
uses the Markdown blockquote syntax followed by the type of alert.
You can use alerts in any text box that supports Markdown.

You can use the following types of alerts:

- Note: information that users should take into account, even when skimming:

  ```markdown
  > [!note]
  > The following information is useful.
  ```

- Tip: Optional information to help a user be more successful:

  ```markdown
  > [!tip]
  > Tip of the day.
  ```

- Important: Crucial information necessary for users to succeed:

  ```markdown
  > [!important]
  > This is something important you should know.
  ```

- Caution: Negative potential consequences of an action:

  ```markdown
  > [!caution]
  > You need to be very careful about the following.
  ```

- Warning: Critical potential risks:

  ```markdown
  > [!warning]
  > The following would be dangerous.
  ```

The title text shown for an alert defaults to the name of the alert. For example,
> [!warning] alert has the title Warning.

To override an alert block's title, enter any text on the same line.
For example, to use the warning color but have Data deletion as the title:

```markdown
> [!warning] Data deletion
> The following instructions will make your data unrecoverable.
```

Multiline blockquotes also support the alert syntax. This
allows you to wrap large and more complex text in an alert.

```markdown
>>> [!note] Things to consider
You should consider the following ramifications:

1. consideration 1
1. consideration 2
>>>
```

The alerts render as:

How Markdown alerts are rendered in GitLab

## Colors

Markdown does not support changing text color.

You can write a color code in the formats: HEX, RGB, or HSL.

- HEX:  #RGB[A]  or  #RRGGBB[AA] 
- RGB:  RGB[A](R, G, B[, A]) 
- HSL:  HSL[A](H, S, L[, A]) 

Named colors are not supported.

In the GitLab application (but not the GitLab documentation) color codes in backticks
display a color chip next to the color code. For example:

```markdown
- `#F00`
- `#F00A`
- `#FF0000`
- `#FF0000AA`
- `RGB(0,255,0)`
- `RGB(0%,100%,0%)`
- `RGBA(0,255,0,0.3)`
- `HSL(540,70%,50%)`
- `HSLA(540,70%,50%,0.3)`
```

This example only works when [rendered in GitLab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/doc/user/markdown.md#colors):

- #F00
- #F00A
- #FF0000
- #FF0000AA
- RGB(0,255,0)
- RGB(0%,100%,0%)
- RGBA(0,255,0,0.3)
- HSL(540,70%,50%)
- HSLA(540,70%,50%,0.3)

### Escape color codes

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/359069) in GitLab 18.3.

To display a color code as inline code without generating a color chip, prefix it with a backslash ( \ ).

For example:

- \#FF0000
- \RGB(255,0,0)
- \HSL(0,100%,50%)

In all cases, the backslash is removed, and no color chip is rendered in the output.

Use when you want to include values like issue numbers in inline code
without accidentally triggering a color chip.

## Emoji

You can use emoji anywhere GitLab Flavored Markdown is supported.
For example:

```markdown
Sometimes you want to :monkey: around a bit and add some :star2: to your
:speech_balloon:. Well we have a gift for you: emoji!

You can use it to point out a :bug: or warn about :speak_no_evil: patches.
And if someone improves your really :snail: code, send them some :birthday:.
People :heart: you for that.

If you're new to this, don't be :fearful:. You can join the emoji :family:.
Just look up one of the supported codes.
```

When rendered, the example looks similar to:
