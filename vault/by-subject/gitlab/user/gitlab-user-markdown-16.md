---
title: "GitLab Flavored Markdown (GLFM): Code spans and blocks"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Flavored Markdown (GLFM): Code spans and blocks."
relates_to: ["gitlab-user-markdown", "gitlab-user-markdown-15", "gitlab-user-markdown-17"]
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Flavored Markdown (GLFM): Code spans and blocks.

## Code spans and blocks

Highlight anything that should be viewed as code and not standard text.

Inline code is formatted with single backticks `` ` ``:

```markdown
Inline `code` has `back-ticks around` it.
```

When rendered, the example looks similar to:

> Inline `code` has `back-ticks around` it.

For a similar effect with a larger code example, you can use a code block.
To create a code block:

- Fence an entire block of code with triple backticks (```` ``` ````). You can use more than three backticks,
  as long as both the opening and closing set have the same number.
- Fence an entire block of code with triple tildes (`~~~`).
- Indent it four or more spaces.

For example:

````markdown
Python code block:

```python
def function():
    #indenting works just fine in the fenced code block
    s = "Python code"
    print(s)
```

Markdown code block using 4 spaces:

    Using 4 spaces
    is like using
    3-backtick fences.

JavaScript code block using tildes:

~~~javascript
const s = "JavaScript syntax highlighting";
alert(s);
~~~
````

The three previous examples render as:

> Python code block:
>
> ```python
> def function():
>     #indenting works just fine in the fenced code block
>     s = "Python code"
>     print(s)
> ```
>
> Markdown code block using 4 spaces:
>
> ```plaintext
> Using 4 spaces
> is like using
> 3-backtick fences.
> ```
>
> JavaScript code block using tildes:
>
> ```javascript
> const s = "JavaScript syntax highlighting";
> alert(s);
> ```

## Syntax highlighting

GitLab uses the [Rouge Ruby library](https://github.com/rouge-ruby/rouge) for more colorful syntax
highlighting in code blocks. For a list of supported languages visit the
[Rouge project wiki](https://github.com/rouge-ruby/rouge/wiki/List-of-supported-languages-and-lexers).
Syntax highlighting is supported only in code blocks, so you can't highlight inline code.

To fence and apply syntax highlighting to a block of code, append the code language
to the opening code declaration, after the three back-ticks (```` ``` ````) or three tildes (`~~~`).

Code blocks that use `plaintext` or have no code language specified have no syntax highlighting:

````plaintext
```
No language indicated, so **no** syntax highlighting.
s = "No highlighting is shown for this line."
But let's throw in a <b>tag</b>.
```
````

When rendered, the example looks similar to:

> ```plaintext
> No language indicated, so **no** syntax highlighting.
> s = "No highlighting is shown for this line."
> But let's throw in a <b>tag</b>.
> ```

## Embed code from a repository

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/246838) in GitLab 19.4 [with a feature flag](../administration/feature_flags/_index.md) named `blob_permalink_embed`. Disabled by default.
- Generally available in GitLab 19.5. Feature flag `blob_permalink_embed` removed.

{{< /history >}}

When you paste a [permalink](project/repository/files/_index.md#create-permalinks) to lines of a file
in a repository, GitLab replaces the link with a syntax-highlighted snippet of those lines.
The embed header shows the path to the file and the lines the embed displays.
To go to the file at that commit, select the header or a line number.

To embed code from a repository:

1. [Create a permalink](project/repository/files/_index.md#create-permalinks) to a single line, or to
   a range of lines, in a file.
1. Paste the permalink in a comment or description, in a paragraph of its own.

For example:

```markdown
The external URL is configured here:

https://gitlab.com/gitlab-org/gitlab/-/blob/d768310246d88433a5534576776939d81846f19e/config/gitlab.yml.example#L35-37
```

The permalink must:

- Point to a project on the same GitLab instance.
- Contain the full 40-character commit SHA. Links that use a branch or tag name are not embedded.
- End with a line or line range anchor, like `#L27` or `#L27-30`.
- Be the only content in its paragraph, and its link text must match its URL.
  A permalink pasted as plain text meets both of these conditions.
