---
title: "GitLab Flavored Markdown (GLFM): Embedded content"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Flavored Markdown (GLFM): Embedded content."
relates_to: ["gitlab-user-markdown", "gitlab-user-markdown-14", "gitlab-user-markdown-16"]
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Flavored Markdown (GLFM): Embedded content.

## Embedded content

{{< details >}}

- Status: Experiment

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/204952) in GitLab 18.5 [with a feature flag](../administration/feature_flags/_index.md) named `allow_iframes_in_markdown`. Disabled by default.
- Embed providers [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/599713) in GitLab 19.5. Embed providers replace the allowlist of domains.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

Image tags that link to content from an allowed embed provider render as embedded content.
The content loads in a sandboxed frame, with a label that shows where it loads from.
For some providers, you must select **Load external content** before the content loads.
If a URL doesn't match an allowed provider, it renders as a standard image.

GitLab defines the available embed providers. Administrators choose which providers to allow:

- In the **Admin** area, in **Settings** > **General**, in the **Embedded content** section.
- With the [application settings API](../api/settings.md#available-settings), by using the
  `iframe_rendering_enabled` and `iframe_rendering_allowlist` attributes.

The following embed providers are available:

| Provider | ID        | Accepted URLs |
|----------|-----------|---------------|
| YouTube  | `youtube` | `https://www.youtube.com/watch?v=<id>`, `https://youtu.be/<id>`, or `https://www.youtube.com/embed/<id>` |
| Figma    | `figma`   | `https://www.figma.com/<type>/<id>` or `https://embed.figma.com/<type>/<id>`, where `<type>` is `proto`, `design`, `board`, `file`, or `slides` |

You can also paste the `<iframe>` embed code from the provider.

For example, if the YouTube provider is allowed:

```markdown
![Demo: JSON Tables in Markdown](https://www.youtube.com/watch?v=12yWKw1AdKY)
```

## Blockquotes

Use a blockquote to highlight information, such as a side note. It's generated
by starting the lines of the blockquote with `>`:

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
> > This very long line is still quoted properly when it wraps. Keep writing to make sure this line is long enough to actually wrap for everyone. You can also *use* **Markdown** in a blockquote.

### Multiline blockquote

Create multi-line blockquotes fenced by `>>>`:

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
> you can quote that without having to manually prepend `>` to every line!
