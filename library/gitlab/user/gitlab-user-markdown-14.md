---
title: "GitLab Flavored Markdown (GLFM): Images"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Images."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-13.md
  - by-subject/gitlab/user/gitlab-user-markdown-15.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Images.

## Images

- Opening images in an overlay [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/377398) in GitLab 18.6.
- Transparency checkerboard toggle [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/224872) in GitLab 18.10.

Embed images using inline or reference links prepended with a !. For example:

```markdown
![GitLab logo](img/markdown_logo_v17_11.png "Title Text")
```

> GitLab logo

In image links:

- Text in the square brackets ([ ]) becomes the image alt text.
- Text in double quotes after the image link path becomes the title text.
  To see title text, hover over the image.

For more information, see accessible images and videos.

When an image is selected, it opens in an overlay.

If an image has transparent areas, hover over it and select 
to show a checkerboard background.
The checkerboard makes transparent areas visible against any theme.
 appears on PNG, WebP, and GIF images if at least 5% of their pixels have some degree of transparency (are not fully opaque).
Images with fewer than 5% transparent pixels do not show the toggle.

## Videos

Image tags that link to files with a video extension are automatically converted to
a video player. The valid video extensions are .mp4, .m4v, .mov, .webm, and .ogv:

Here's an example video:

```markdown
![Sample Video](img/markdown_video.mp4)
```

This example only works when [rendered in GitLab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/doc/user/markdown.md#videos):

> Sample Video

## Change image or video dimensions

You can control the width and height of an image or video by following the image with
an attribute list.
Set each value in pixels, such as 100 or 100px, or as a percentage, such as 75%.
The attribute list can span multiple lines.
If the attribute list has a syntax error, such as foo in {width=100 foo},
GitLab shows the whole list as text.

For example:

```markdown
![GitLab logo](img/markdown_logo_v17_11.png "Title Text"){width=100 height=100px}

![GitLab logo](img/markdown_logo_v17_11.png "Title Text"){width=75%}
```

This example only works when [rendered in GitLab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/doc/user/markdown.md#change-image-or-video-dimensions):

> GitLab logo{width=100 height=100px}

You can also use the img HTML tag instead of Markdown and set its height and
width attributes.

When you paste a higher resolution PNG image into a Markdown text box [in GitLab 17.1 and later](https://gitlab.com/gitlab-org/gitlab/-/issues/419913),
dimensions are always appended. The dimensions are automatically adjusted to
accommodate for retina (and other higher-resolution) displays. For instance,
a 144ppi image is resized to 50% of its dimensions, whereas a 96ppi image is
resized to 75% of its dimensions.

When selected, images open in an overlay scaled to either 100% or the largest size that fits in the window.

## Float an image beside text

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/224950) in GitLab 19.4.

A floated image sits on the left or right side of the content, and text wraps around it.
To float an image, follow it with an attribute list that contains a float class:

- .float-left floats the image to the left.
- .float-right floats the image to the right.
- .float-none doesn't float the image, which is the default.

You can combine a float class with image dimensions.
For example:

```markdown
![GitLab logo](img/markdown_logo_v17_11.png "Title Text"){.float-right width=100}
This text wraps around the left side of the image.
```

This example only works when [rendered in GitLab](https://gitlab.com/gitlab-org/gitlab/-/blob/master/doc/user/markdown.md#float-an-image-beside-text):

> GitLab logo{.float-right width=100}
> This text wraps around the left side of the image.

You can also use the img HTML tag with a float-left, float-right, or float-none class:

```html
<img src="img/markdown_logo_v17_11.png" alt="GitLab logo" class="float-right" width="100">
```

GitLab removes any other classes from the image.

You can't float videos or audio.
