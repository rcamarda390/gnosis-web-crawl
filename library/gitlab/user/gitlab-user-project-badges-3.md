---
title: "Badges: Basic customization"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/badges
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Badges: Basic customization."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-badges.md
  - by-subject/gitlab/user/gitlab-user-project-badges-2.md
  - by-subject/gitlab/user/gitlab-user-project-badges-4.md
---

# Badges

> Source: https://docs.gitlab.com/user/project/badges · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Badges: Basic customization.

## Basic customization

You can customize the following aspects of all badge types:

- Style
- Key text
- Key width
- Value width

#### Style

Pipeline, coverage, release, and custom badges can be rendered in different styles by adding the style=style_name parameter to the URL. Two styles are available:

- Flat (default):

  ```plaintext
  https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg?style=flat
  ```

- Flat square:

  ```plaintext
  https://gitlab.example.com/<namespace>/<project>/badges/<branch>/coverage.svg?style=flat-square
  ```

#### Key text

The text for the left side on the badge can be customized. For example, to differentiate between multiple coverage jobs that run in the same pipeline.

Customize the badge key text by adding the key_text=custom_text parameter to the URL:

```plaintext
https://gitlab.example.com/gitlab-org/gitlab/badges/main/coverage.svg?job=karma&key_text=Frontend+Coverage&key_width=130
```

#### Key width

Customize the badge key width by adding the key_width=width parameter to the URL:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/coverage.svg?key_width=130
```

#### Value width

Customize the badge value width by adding the value_width=width parameter to the URL:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/coverage.svg?value_width=130
```

## Custom badges

Custom badges give you complete control over both sides of the badge. Unlike standard badges that show predefined information (like pipeline status), custom badges let you:

- Display any text on either side of the badge
- Use custom colors
- Show project-specific information
- Create dynamic badges using placeholders

In addition to the basic customization options, custom badges support these additional customization options:

- Key color
- Value color
- Value text

You can add a custom badge by using the following link:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg
```

For example, you can use placeholders to create a badge for the latest tag:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?key_text=Latest_tag&value_text=%{latest_tag}&key_color=white&value_color=7bc043
```

> [!warning]
> Placeholders allow badges to expose otherwise-private information, such as the default branch or commit SHA when the project is configured to have a private repository. This behavior is intentional, as badges are intended to be used publicly. Avoid using these placeholders if the information is sensitive.

#### Value text

Customize the text displayed on the right side by adding the value_text=text parameter to the URL:

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?value_text=badge
```

#### Value color

Customize the background color on the right side by adding the value_color=color parameter to the URL:

Colors can be passed as:

- [A named color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/named-color), for example blue
- Hexadecimal representation like fff or 7bc043 (without leading #)

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?value_color=red
```

#### Key color

## Custom badges (cont. 1)

Customize the background color on the left side by adding the value_color=color parameter to the URL:

Colors can be passed as:

- [A named color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/named-color), for example blue
- Hexadecimal representation like fff or 7bc043 (without leading #)

```plaintext
https://gitlab.example.com/%{project_path}/-/badges/custom.svg?key_color=green
```
