---
title: "Badges: Custom badges"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Badges: Custom badges."
relates_to: ["gitlab-user-project-badges", "gitlab-user-project-badges-3", "gitlab-user-project-badges-5"]
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Badges: Custom badges.

## Custom badges

Custom badges give you complete control over both sides of the badge. Unlike standard badges that show predefined information (like pipeline status), custom badges let you:

- Display any text on either side of the badge
- Use custom colors
- Show project-specific information
- Create dynamic badges using [placeholders](#placeholders)

In addition to the [basic customization options](#basic-customization), custom badges support these additional customization options:

- [Key color](#key-color)
- [Value color](#value-color)
- [Value text](#value-text)

You can add a custom badge by using the following link:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg
```

For example, you can use [placeholders](#placeholders) to create a badge for the latest tag:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?key_text=Latest_tag&value_text=%{latest_tag}&key_color=white&value_color=7bc043
```

> [!warning]
> Placeholders allow badges to expose otherwise-private information, such as the default branch or commit SHA when the project is configured to have a private repository. This behavior is intentional, as badges are intended to be used publicly. Avoid using these placeholders if the information is sensitive.

#### Value text

Customize the text displayed on the right side by adding the `value_text=text` parameter to the URL:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?value_text=badge
```

#### Value color

Customize the background color on the right side by adding the `value_color=color` parameter to the URL:

Colors can be passed as:

- [A named color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/named-color), for example `blue`
- Hexadecimal representation like `fff` or `7bc043` (without leading `#`)

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?value_color=red
```

#### Key color

## Custom badges (cont. 1)

Customize the background color on the left side by adding the `value_color=color` parameter to the URL:

Colors can be passed as:

- [A named color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/named-color), for example `blue`
- Hexadecimal representation like `fff` or `7bc043` (without leading `#`)

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?key_color=green
```

## Add a custom badge image

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the project or group.
- You must have a valid URL that points directly to the desired image for the badge. If the image is in a GitLab repository, use the raw link to the image.

To add a custom badge with an image:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Badges**.
1. Under **Name**, enter the name for the badge.
1. Under **Link**, enter the URL that the badge should point to.
1. Under **Badge image URL**, enter the URL for your custom image. For example, to use an image from your repository:

   ```plaintext
   https://gitlab.example.com/<project_path>/-/raw/<default_branch>/custom-image.svg
   ```

1. Select **Add badge**.

To use custom images generated through a pipeline, see [accessing the latest job artifacts by URL](../../ci/jobs/job_artifacts.md#by-job-name-and-branch).

## Edit a badge

To edit a badge in a project or group:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **Badges**.
1. Next to the badge you want to edit, select **Edit** ({{< icon name="pencil" >}}).
1. Edit the **Name**, **Link**, or **Badge image URL**.
1. Select **Save changes**.
