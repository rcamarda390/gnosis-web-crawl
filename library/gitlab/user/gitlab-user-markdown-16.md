---
title: "GitLab Flavored Markdown (GLFM): Blockquotes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Blockquotes."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-15.md
  - by-subject/gitlab/user/gitlab-user-markdown-17.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Blockquotes.

## Blockquotes

Use a blockquote to highlight information, such as a side note. It's generated
by starting the lines of the blockquote with >:

```markdown
> Blockquotes help you emulate reply text.
> This line is part of the same quote.

Quote break.

> This very long line is still quoted properly when it wraps. Keep writing to make sure this line is long enough to actually wrap for everyone. You can also *use* **Markdown** in a blockquote.
```

When rendered, the example looks similar to:

> > Blockquotes help you emulate reply text.
> > This line is part of the same quote.
>
> Quote break.
>
> > This very long line is still quoted properly when it wraps. Keep writing to make sure this line is long enough to actually wrap for everyone. You can also *use* Markdown in a blockquote.

### Multiline blockquote

Create multi-line blockquotes fenced by >>>:

```markdown
>>>
If you paste a message from somewhere else

that spans multiple lines,

you can quote that without having to manually prepend `>` to every line!
>>>
```

> If you paste a message from somewhere else
>
> that spans multiple lines,
>
> you can quote that without having to manually prepend > to every line!

## Code spans and blocks

Highlight anything that should be viewed as code and not standard text.

Inline code is formatted with single backticks   ``:

```markdown
Inline `code` has `back-ticks around` it.
```

When rendered, the example looks similar to:

> Inline code has back-ticks around it.

For a similar effect with a larger code example, you can use a code block.
To create a code block:

- Fence an entire block of code with triple backticks (``  ``). You can use more than three backticks,
  as long as both the opening and closing set have the same number.
- Fence an entire block of code with triple tildes (~~~).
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

GitLab uses the [Rouge Ruby library](https://codeberg.org/rouge-ruby/rouge) for more colorful syntax
highlighting in code blocks. For a list of supported languages visit the
[Rouge project](https://codeberg.org/rouge-ruby/rouge/src/branch/main/docs/Languages.md).
Syntax highlighting is supported only in code blocks, so you can't highlight inline code.

To fence and apply syntax highlighting to a block of code, append the code language
to the opening code declaration, after the three back-ticks (``  ) or three tildes (~~~`).

Code blocks that use plaintext or have no code language specified have no syntax highlighting:

````plaintext
```
No language indicated, so **no** syntax highlighting.
s = "No highlighting is shown for this line."
But let's throw in a <b>tag</b>.
```
````

When rendered, the example looks similar to:

> ```plaintext
> No language indicated, so no syntax highlighting.
> s = "No highlighting is shown for this line."
> But let's throw in a <b>tag</b>.
> ```
