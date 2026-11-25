---
title: "GitLab Flavored Markdown (GLFM): Placeholders"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/markdown
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Flavored Markdown (GLFM): Placeholders."
relates_to:
  - by-subject/gitlab/user/gitlab-user-markdown.md
  - by-subject/gitlab/user/gitlab-user-markdown-22.md
  - by-subject/gitlab/user/gitlab-user-markdown-24.md
---

# GitLab Flavored Markdown (GLFM)

> Source: https://docs.gitlab.com/user/markdown · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Flavored Markdown (GLFM): Placeholders.

## Placeholders

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/14389) in GitLab 18.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named markdown_placeholders. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.
> This feature is available for testing, but not ready for production use.

Placeholders can be used to display certain types of changeable data, such as a project's title
or latest tag. They are filled in each time the Markdown is rendered.

The syntax is %{PLACEHOLDER}.

| Placeholder               | Example value       | Description |
|---------------------------|---------------------|-------------|
| %{gitlab_server}        | gitlab.com        | Server of a project |
| %{gitlab_pages_domain}  | pages.gitlab.com  | Domain hosting GitLab Pages |
| %{project_path}         | gitlab-org/gitlab | Path of a project including the parent groups |
| %{project_name}         | gitlab            | Name of a project |
| %{project_id}           | 278964            | Database ID associated with a project |
| %{project_namespace}    | gitlab-org        | Project namespace of a project |
| %{project_title}        | GitLab            | Title of a project |
| %{group_name}           | gitlab-org        | Group of a project |
| %{default_branch}       | main              | Default branch name configured for a project's repository |
| %{current_ref}          | feature-branch    | Current ref (branch, tag, or commit SHA) being viewed |
| %{commit_sha}           | ad10e011ce65492322037633ebc054efde37b143 | ID of the most recent commit to the default branch of a project's repository |
| %{latest_tag}           | v17.10.7-ee       | Latest tag added to the project's repository |
| %{merge_request_iid}    | 57                | IID of the merge request in the project. Available only in the description of a merge request, after the merge request is created. |

## Placeholders (cont. 1)

GitLab replaces placeholders in text, link URLs, and image URLs.
It doesn't replace placeholders in link or image titles, or in raw HTML blocks like <table>.
In the host of a URL, GitLab replaces only %{gitlab_server} and %{gitlab_pages_domain}.
It replaces other placeholders only in the path, query, or fragment of a URL.

If the value of a placeholder is unavailable, for example because you don't have access to the
project, the placeholder is removed from the rendered text.
The exception is %{merge_request_iid}.
When no merge request is available, like in a comment or before the merge request is created,
the placeholder text shows as unchanged.

GitLab replaces placeholders in up to 100 places in each field, like a description or comment.
Each placeholder in text counts as one. A link or image URL counts as one, no matter how many
placeholders it contains. Any additional placeholders are shown unchanged.

To display a placeholder without replacing it, put it in a code span or code block.
