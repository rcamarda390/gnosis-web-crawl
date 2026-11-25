---
title: "GitLab Flavored Markdown (GLFM): HTML comments"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): HTML comments."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-25.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): HTML comments.

## HTML comments

You can use HTML comments in GitLab Flavored Markdown to add notes or explanations that aren't
visible in the rendered output.

Use HTML comments to:

- Add notes for other contributors.
- Temporarily hide content without deleting it.
- Provide context or explanations that shouldn't appear in the final document.
- Add metadata or processing instructions.

When using HTML comments, you should:

- Use them sparingly to avoid cluttering the source.
- Keep them concise and relevant.
- Use them for temporary notes rather than permanent documentation.
- Avoid including sensitive or confidential information. HTML comments are visible to anyone who can view the Markdown source.

HTML comments use the standard HTML syntax <!-- comment text --> and can span single or multiple
lines:

```html
<!-- This is a single-line comment -->

<!--
This is a multi-line comment
that spans several lines
and won't be visible in the rendered output
-->

This text is visible.
<!-- This comment between paragraphs is hidden -->
This text is also visible.
```

When rendered, only the visible text appears:

> This text is visible.
>
> This text is also visible.

#### Comments in code blocks

HTML comments inside code blocks are treated as literal text and are displayed:

````markdown
```html
<!-- This comment will be visible in the code block -->
<div>Content</div>
```
````

## Related topics

- [Comrak Markdown extension specifications](https://comrak.ee/docs.html)
