---
title: "GitLab Flavored Markdown (GLFM): Embed code from a repository"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Embed code from a repository."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-16.md
  - by-subject/gitlab/user/gitlab-user-markdown-18.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Embed code from a repository.

## Embed code from a repository

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/246838) in GitLab 19.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named blob_permalink_embed. Disabled by default.
- Generally available in GitLab 19.5. Feature flag blob_permalink_embed removed.

When you paste a [permalink](https://docs.gitlab.com/user/project/repository/files/_index.md#create-permalinks) to lines of a file
in a repository, GitLab replaces the link with a syntax-highlighted snippet of those lines.
The embed header shows the path to the file and the lines the embed displays.
To go to the file at that commit, select the header or a line number.

To embed code from a repository:

1. [Create a permalink](https://docs.gitlab.com/user/project/repository/files/_index.md#create-permalinks) to a single line, or to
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
- End with a line or line range anchor, like #L27 or #L27-30.
- Be the only content in its paragraph, and its link text must match its URL.
  A permalink pasted as plain text meets both of these conditions.

## Limits

GitLab does not embed:

- Ranges of more than 100 lines, or ranges that end after line 5000.
- Ranges that start after the last line of the file.
- Binary files, files larger than 10 MB, and files stored in [Git LFS](https://docs.gitlab.com/topics/git/lfs/_index.md).
- More than 10 embeds in a single Markdown document.

If a range ends after the last line of the file, GitLab still embeds it, and the embed stops at the
last line.

## Cross-project permalinks

A permalink to a different project is embedded only for users who can view the code in that project.
Other users see the permalink instead, so you and the readers of your comment might not see the same
content.

## Email notifications

GitLab embeds code in an email notification only when diff previews are turned on for both of the following:

- The project or group the notification comes from.
- The project the permalink points to.

GitLab never embeds code in Service Desk emails. In these situations, the email shows the permalink
instead. You can turn off diff previews for a
[project](by-subject/gitlab/user/gitlab-user-project-settings.md) or for
[all projects in a group](https://docs.gitlab.com/user/group/manage.md#disable-diff-previews-in-email-notifications).

## Diagrams and flowcharts

You can generate diagrams from text by using:

- [Mermaid](https://mermaidjs.github.io/)
- [PlantUML](https://plantuml.com)
- [Kroki](https://kroki.io) to create a wide variety of diagrams.

In wikis, you can also add and edit diagrams created with the [diagrams.net editor](https://docs.gitlab.com/user/project/wiki/markdown.md#diagramsnet-editor).
