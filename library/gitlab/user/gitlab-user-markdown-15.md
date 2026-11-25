---
title: "GitLab Flavored Markdown (GLFM): Audio"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Audio."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-14.md
  - by-subject/gitlab/user/gitlab-user-markdown-16.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Audio.

## Audio

Similar to videos, link tags for files with an audio extension are automatically converted to
an audio player. The valid audio extensions are .mp3, .oga, .ogg, .spx, and .wav:

Here's an example audio clip:

```markdown
![Sample Audio](img/markdown_audio.mp3)
```

This example only works when [rendered in GitLab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/doc/user/markdown.md#audio):

> Sample Audio

## Hide the video or audio download option

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/634250) in GitLab 19.6.

To hide the download option of a video or audio player, follow the video or audio with
the controlslist=nodownload attribute. You can also write the attribute as controlsList.

For example:

```markdown
![Sample Audio](img/markdown_audio.mp3){controlslist=nodownload}
```

The attribute has no effect on images.
Some browsers don't support the controlslist attribute and still show the download option.

This setting doesn't prevent downloads. Anyone who can view the video or audio can still
download the file, for example from its URL.

## Embedded content

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/204952) as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) in GitLab 18.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named allow_iframes_in_markdown. Disabled by default.
- Embed providers [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/599713) in GitLab 19.5. Embed providers replace the allowlist of domains.
- Option to load external content on request [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254949) in GitLab 19.5.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/596742) in GitLab 19.7. Feature flag allow_iframes_in_markdown removed.

Image tags that link to content from an allowed embed provider render as embedded content.
The content loads in a browser sandbox, below a banner that shows the host the content loads from.
To open the content on the provider's site in a new tab, in the banner, select.
When the content loads, the provider receives your IP address and browser information.

Some providers do not load content automatically.
For these providers, a placeholder shows the provider and host instead.
To load the content, select.

If a URL does not match an allowed provider, does not use HTTPS, or is inside a link, it renders as
a standard image.
Where embedded content cannot load, like in email notifications, it displays as a link to the
content on the provider's site.

GitLab defines a set of embed providers.
On GitLab Self-Managed, administrators can also add their own.
Administrators [choose which embed providers to allow](https://docs.gitlab.com/administration/settings/embedded-content.md).

GitLab defines the following embed providers:

## Embedded content (cont. 1)

| Provider | ID        | Loads automatically | Accepted URLs |
|----------|-----------|---------------------|---------------|
| YouTube  | youtube | Yes                 | https://www.youtube.com/watch?v=<id>, https://youtu.be/<id>, or https://www.youtube.com/embed/<id> |
| Figma    | figma   | No                  | https://www.figma.com/<type>/<id> or https://embed.figma.com/<type>/<id>, where <type> is proto, design, board, file, or slides |

On GitLab.com, all of these embed providers are allowed.
To add embedded content in the rich text editor, see
[embed external content](https://docs.gitlab.com/user/rich_text_editor.md#embed-external-content).

For example, if the YouTube provider is allowed:

```markdown
![Demo: JSON Tables in Markdown](https://www.youtube.com/watch?v=12yWKw1AdKY)
```

You can also paste the <iframe> embed code from the provider.
GitLab uses only the src, width, and height attributes of the embed code.
For example:

```html
<iframe width="560" height="315" src="https://www.youtube.com/embed/12yWKw1AdKY"></iframe>
```

To change the size of embedded content, use the same syntax as for
images and videos, and set both the width and the height.
If you set neither, embedded content is 560 pixels wide and 315 pixels high.
